# Email sender DNS setup — tigretechnology.com

Purpose: get `bookings@notify.tigretechnology.com` verified so booking
confirmations send from the brand domain instead of a provider default.

**Owner action required.** These records live in the GoDaddy account that holds
`tigretechnology.com`. There is no API path from this repo or from the connected
integrations (the only GoDaddy app exposed through Zapier is GoDaddy CRM, which
has no DNS actions), so the records must be added by hand in the GoDaddy UI.

## Status

| Check | Expected | Last observed (2026-08-23) |
|-------|----------|-----------------------------|
| Apex nameservers | `ns65/ns66.domaincontrol.com` (GoDaddy-managed) | ✅ as expected |
| `TXT _lovable-email.tigretechnology.com` | verification token | ❌ NXDOMAIN — not created |
| `NS notify.tigretechnology.com` | `ns3` + `ns4.lovable.cloud` | ❌ NXDOMAIN — not created |

Until both records exist and propagate, verification cannot complete and the
subdomain sender stays inactive.

## Click path

GoDaddy → **My Products** → `tigretechnology.com` → **DNS** → **Add New Record**

### Record 1 — TXT (domain verification)

| Field | Value |
|-------|-------|
| Type | `TXT` |
| Name | `_lovable-email` |
| Value | `lovable_email_verify=2362e82343e4da1d7ec14796cdbef47564fe1e6adf66266573ffa2e5d5e533f8` |
| TTL | 1 Hour |

### Records 2 and 3 — NS (delegate the `notify` subdomain)

Two separate records, same Name, one nameserver each:

| Field | Record 2 | Record 3 |
|-------|----------|----------|
| Type | `NS` | `NS` |
| Name | `notify` | `notify` |
| Value | `ns3.lovable.cloud` | `ns4.lovable.cloud` |

### Gotcha

GoDaddy appends the zone automatically. Enter `_lovable-email` and `notify`
only — pasting the fully qualified hostname produces
`_lovable-email.tigretechnology.com.tigretechnology.com`, which silently fails
verification.

## Verifying

`dig` is not installed in the remote session containers, and public DNS-over-HTTPS
resolvers are blocked by the agent proxy. Plain UDP/53 to `8.8.8.8` does work, so
use the bundled checker:

```bash
python3 docs/yeti_boardroom/scripts/check-email-dns.py
```

It prints the apex NS set plus the two records above and exits non-zero while
either is still missing. Records normally appear within a few minutes of saving;
the 1-hour TTL only affects re-reads of a record that already resolved.

Where `dig` is available, the equivalents are:

```bash
dig +short TXT _lovable-email.tigretechnology.com
dig +short NS  notify.tigretechnology.com
```

## Fallback if this stays blocked

Two domains are already verified for sending in Resend — `yetiroofingservices.com`
and `rapidroofquote.com`. Either can carry booking confirmations today by changing
only the `from:` address, with no DNS work. Use that if the GoDaddy records can't
be added promptly; switch back to `bookings@notify.tigretechnology.com` once
verification lands.
