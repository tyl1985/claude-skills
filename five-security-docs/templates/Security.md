# Security.md

> The rules every feature follows: how the app handles input, secrets, uploads, costly requests and errors.
>
> Status key: **VERIFIED** (checked in code/settings) · **UNVERIFIED** (written down, not yet checked) · **TODO** (not built yet)

## Scope

- **App:** [one-line description from the app brief]
- **Covers:** [forms, API endpoints, uploads, background jobs, admin tools…]
- **Stack:** [framework, database, hosting, auth provider, storage, third-party APIs]
- **Out of scope:** [anything deliberately excluded, and why]

## Security rules

Every rule says *where* it is enforced and *how* to test it. Never mark a rule VERIFIED until someone has checked it.

| # | Rule | Enforced where | How to test | Status |
|---|------|----------------|-------------|--------|
| S1 | All input from forms and API requests is validated **on the server** (type, length, allowed values). Client-side checks are only for convenience. | [e.g. request schema in `api/…`] | Send the request directly (curl/devtools) with invalid values; it is rejected. | UNVERIFIED |
| S2 | Only allowed fields can be written. Extra fields (e.g. `role`, `owner_id`) are ignored or rejected. | [e.g. allow-list in update handler] | Submit a profile update with an extra `role=admin`; the saved role is unchanged. | UNVERIFIED |
| S3 | Database queries use parameterised queries or the ORM; no string-built SQL with user input. | [data access layer] | Code search for string-concatenated queries; try a quote/`' OR 1=1` input. | UNVERIFIED |
| S4 | Secret keys live only on the server (env vars / secret manager), never in browser-delivered code or the repo. | [hosting env settings] | Search the built frontend bundle and git history for key prefixes. | UNVERIFIED |
| S5 | Uploads are limited by type, size and count; stored privately; served only after a permission check. | [upload handler, storage bucket policy] | Upload a wrong type and an oversized file; both are rejected. | UNVERIFIED |
| S6 | Costly actions (AI calls, emails, exports, sign-ups) are rate-limited per user/IP. | [middleware / provider setting] | Fire repeated requests; they are throttled after the limit. | UNVERIFIED |
| S7 | Errors shown to users are generic; stack traces, queries and secrets never reach the client. Details go to server logs without private data. | [error handler] | Trigger an error; the response shows no internal details. | UNVERIFIED |

### Example — changing a profile
Rule: a profile update may change the display name, never the user's role.
Check: submit an extra `role=admin` field and confirm the stored role stays the same.

## Open questions

- [ ] [Anything still unknown from the app brief, e.g. "Which rate-limit feature does our host support?"]
