# Auth.md

> Who can do what. Login identifies the person; permission checks decide which records and actions they may touch.
>
> Status key: **VERIFIED** · **UNVERIFIED** · **TODO** — mark any provider behaviour you have not confirmed as UNVERIFIED.

## Login

- **Provider / framework:** [use an established one, e.g. the framework's auth library or a hosted identity provider]
- **Methods:** [email + password, magic link, OAuth (Google/GitHub), passkeys…]
- **MFA:** [required for whom / optional / not yet]
- **Session type & lifetime:** [cookie session / token; idle timeout; absolute timeout]

## Permission table

For each role, what it can view, create, change and delete. Hiding a button is not a permission check — the **server** must reject forbidden requests.

| Role | View | Create | Change | Delete | Server check location |
|------|------|--------|--------|--------|-----------------------|
| Anonymous | [public pages only] | [sign-up] | — | — | [route guard] |
| Customer | Own records only | Own records | Own records | Own records | [ownership check in `…`] |
| Staff | [assigned customers] | [ ] | [ ] | [ ] | [ ] |
| Admin | [all] | [ ] | [ ] | [ ] | [ ] |

**Per-record rule:** every read/write of a private record looks it up *by ID **and** owner* (or checks ownership after lookup) before returning or changing it.

## Account and session lifecycle

| Event | Defined behaviour | Test | Status |
|-------|-------------------|------|--------|
| Invitation | [who can invite, link expiry, single-use] | [ ] | UNVERIFIED |
| Account recovery | [reset flow, token expiry, no account enumeration] | [ ] | UNVERIFIED |
| Password / email change | [re-auth required? other sessions revoked?] | [ ] | UNVERIFIED |
| Access removed / account disabled | [existing sessions revoked; signed links expire within X] | [ ] | UNVERIFIED |
| Account deleted | [see Data Security.md] | [ ] | UNVERIFIED |

## Tests

| # | Scenario | Expected | Status |
|---|----------|----------|--------|
| A1 | Customer A downloads A's private PDF | Allowed | NOT RUN |
| A2 | Customer B requests A's PDF by URL or ID | Denied, no file content returned | NOT RUN |
| A3 | After A's access is removed, A's existing session and download links are used | Denied (or behaviour documented above) | NOT RUN |
| A4 | Customer calls an admin-only endpoint directly | Denied | NOT RUN |

## Open questions

- [ ] [e.g. "Does our provider revoke sessions immediately when a user is disabled?"]
