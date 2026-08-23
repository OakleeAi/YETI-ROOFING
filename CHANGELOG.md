# Changelog

All notable documentation changes to the YETI-ROOFING repository are recorded here.

## 2026-08-23

### Added

- Added `docs/yeti_boardroom/dns-email-sender-setup.md`: the GoDaddy DNS records required to verify `bookings@notify.tigretechnology.com` (one TXT verification token plus two NS records delegating `notify.`), the GoDaddy click path and its name-field gotcha, how to verify, and the fallback of sending from an already-verified Resend domain.
- Added `docs/yeti_boardroom/scripts/check-email-dns.py`: raw UDP DNS checker for those records, for containers where `dig` is unavailable and DNS-over-HTTPS is proxy-blocked.

### Changed

- Updated `docs/yeti_boardroom/INDEX.md` with an email sender DNS section.

### Status note

- Verified against live DNS on 2026-08-23: `tigretechnology.com` remains on GoDaddy nameservers (`ns65`/`ns66.domaincontrol.com`); both required records return NXDOMAIN. The records must be added by the account owner in the GoDaddy UI — no connected integration exposes GoDaddy DNS write access.

## 2026-08-12

### Added

- Added `docs/replication/MASTER_PROMPT.md` as the authoritative, merged specification for cloning the Tigre/Yeti lead machine across industries.
- Added explicit client-intake variables, platform isolation rules, agent handoffs, acceptance criteria, launch controls, rollback requirements, and durability guidance.

### Changed

- Updated `docs/yeti_boardroom/INDEX.md` to link to the authoritative replication master prompt and clarify its status.
- Established `CHANGELOG.md` as the repository-level history for future documentation changes.

### Preservation note

- No files were deleted.
- No earlier QUICKSTART or replication-kit file was present in the repository at this revision, so no superseded header was required.
