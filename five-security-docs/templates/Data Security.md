# Data Security.md

> What we collect, why, where every copy lives, who can see it, and when it is removed.
>
> Do not invent legal deadlines, and do not claim a provider setting is enabled until someone has checked it.

## Data inventory

Include files, previews/thumbnails, logs, analytics, backups and copies sent to outside services.

| Data type | Purpose (why we need it) | Where it lives (all copies) | Who can access | Retention / deletion | Status |
|-----------|--------------------------|-----------------------------|----------------|----------------------|--------|
| Account email | Login, notifications | [DB table, auth provider, email service] | Owner, admins | [until account deletion] | UNVERIFIED |
| Uploaded PDFs | Core feature | [storage bucket, preview cache, backups] | Owner, [staff?] | [on user delete; backups expire after X] | UNVERIFIED |
| Server logs | Debugging | [log service] | Developers | [N days] | UNVERIFIED |
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

## Protection rules

| # | Rule | Enforced where | How to test | Status |
|---|------|----------------|-------------|--------|
| D1 | Private files are stored in a non-public location and served only after an ownership check (or via short-lived signed links). | [bucket policy, download route] | Request the raw storage URL while signed out; it fails. | UNVERIFIED |
| D2 | Data is encrypted in transit (HTTPS only) and at rest using the provider's supported encryption. | [host/DB/storage settings] | Check provider settings; check HTTP redirects to HTTPS. | UNVERIFIED |
| D3 | Secrets are kept in a secret manager / env vars, rotated when exposed, never logged. | [ ] | Search logs and repo for secret patterns. | UNVERIFIED |
| D4 | Logs never contain passwords, tokens, file contents or other private content. | [logger config / redaction] | Perform login + upload, then inspect logs. | UNVERIFIED |
| D5 | Only the data needed for a purpose is collected and sent to outside services. | [ ] | Review payloads sent to third parties. | UNVERIFIED |

## Deletion and backups

- **What "delete" means:** remove from active storage **and** derived copies (previews, caches, search index). A "deleted" label in the UI does not prove the file is gone.
- **Backups:** [where, how long they are kept, when deleted data ages out]
- **Outside services:** [how deletion is requested from each, if at all]

### Example — deleting a private PDF
Remove the file from active storage and its preview; record when backup copies expire; confirm the old download link no longer works.

## Open questions

- [ ] [e.g. "How long does our database provider keep point-in-time backups?"]
