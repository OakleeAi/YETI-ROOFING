#!/usr/bin/env python3
"""Check the DNS records that gate the tigretechnology.com email sender.

Uses raw UDP DNS against a public resolver: `dig` is absent from the remote
session containers and DNS-over-HTTPS endpoints are blocked by the agent proxy.

Exit code 0 when both required records resolve, 1 otherwise.
"""
import socket
import struct
import sys

RESOLVER = "8.8.8.8"
TYPE_NUM = {"A": 1, "NS": 2, "CNAME": 5, "SOA": 6, "MX": 15, "TXT": 16}
TYPE_NAME = {v: k for k, v in TYPE_NUM.items()}


def encode_name(name):
    return b"".join(bytes([len(p)]) + p.encode() for p in name.split(".") if p) + b"\0"


def read_name(msg, off):
    parts = []
    while True:
        length = msg[off]
        if length == 0:
            off += 1
            break
        if length & 0xC0 == 0xC0:
            ptr = struct.unpack("!H", msg[off:off + 2])[0] & 0x3FFF
            parts.append(read_name(msg, ptr)[0])
            off += 2
            break
        off += 1
        parts.append(msg[off:off + length].decode("utf-8", "replace"))
        off += length
    return ".".join(p for p in parts if p), off


def query(name, rtype, resolver=RESOLVER, timeout=6):
    """Return (rcode, [(name, type, ttl, value), ...]) for the ANSWER section."""
    msg = struct.pack("!HHHHHH", 0x1234, 0x0100, 1, 0, 0, 0)
    msg += encode_name(name) + struct.pack("!HH", TYPE_NUM[rtype], 1)
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(timeout)
    try:
        sock.sendto(msg, (resolver, 53))
        data, _ = sock.recvfrom(4096)
    finally:
        sock.close()

    qdcount, ancount = struct.unpack("!HH", data[4:8])
    rcode = data[3] & 0xF
    off = 12
    for _ in range(qdcount):
        _, off = read_name(data, off)
        off += 4

    answers = []
    for _ in range(ancount):
        rname, off = read_name(data, off)
        rtype_num, _, ttl, rdlen = struct.unpack("!HHIH", data[off:off + 10])
        off += 10
        rdata = data[off:off + rdlen]
        if rtype_num in (2, 5):
            value = read_name(data, off)[0]
        elif rtype_num == 16:
            value, pos = "", 0
            while pos < rdlen:
                chunk = rdata[pos]
                value += rdata[pos + 1:pos + 1 + chunk].decode("utf-8", "replace")
                pos += 1 + chunk
        elif rtype_num == 15:
            value = f"{struct.unpack('!H', rdata[:2])[0]} {read_name(data, off + 2)[0]}"
        elif rtype_num == 1:
            value = socket.inet_ntoa(rdata)
        else:
            value = rdata.hex()
        off += rdlen
        answers.append((rname, TYPE_NAME.get(rtype_num, rtype_num), ttl, value))
    return rcode, answers


CHECKS = [
    ("tigretechnology.com", "NS", None,
     "apex nameservers (informational)"),
    ("_lovable-email.tigretechnology.com", "TXT",
     "lovable_email_verify=2362e82343e4da1d7ec14796cdbef47564fe1e6adf66266573ffa2e5d5e533f8",
     "Lovable email verification token"),
    ("notify.tigretechnology.com", "NS", "lovable.cloud",
     "delegation of notify. to ns3/ns4.lovable.cloud"),
]


def main():
    failures = 0
    for name, rtype, expect, label in CHECKS:
        try:
            rcode, answers = query(name, rtype)
        except OSError as exc:
            print(f"[ERR ] {rtype:4} {name}: {exc}")
            failures += 1
            continue

        values = [a[3] for a in answers]
        if expect is None:
            print(f"[info] {rtype:4} {name}: {', '.join(values) or '(none)'}")
            continue

        ok = any(expect in v for v in values)
        status = "[ ok ]" if ok else "[MISS]"
        detail = ", ".join(values) if values else ("NXDOMAIN" if rcode == 3 else "no records")
        print(f"{status} {rtype:4} {name}: {detail}")
        if not ok:
            print(f"        expected {label}")
            failures += 1

    if failures:
        print(f"\n{failures} record(s) still missing — see dns-email-sender-setup.md")
        return 1
    print("\nAll required records present.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
