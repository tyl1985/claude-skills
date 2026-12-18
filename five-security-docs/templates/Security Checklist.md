# Security Checklist.md

> The checks that must pass before launch, built from Security.md, Auth.md, Data Security.md and Threat Model.md.
> **Never invent results.** Every item starts as **NOT RUN**.

## Test run

- **Version / commit tested:** [ ]
- **Environment:** [staging / local — fake records only, never production]
- **Run by:** [ ]
- **Date:** [ ]
- **Tools / settings we can inspect:** [ ]

## Result values

| Result | Meaning |
|--------|---------|
| NOT RUN | Nobody has performed this check yet |
| PASS | Performed; actual result matched expected |
| FAIL | Performed; actual result differed — fix and rerun |
| BLOCKED | Could not be performed (e.g. setting not inspectable) — give the reason; never assume it is fine |
| N/A | Does not apply — give the reason |

## Checks

| ID | Source | Owner | Setup | Action | Expected | Actual | Evidence | Result | Blocks launch? |
|----|--------|-------|-------|--------|----------|--------|----------|--------|----------------|
| C1 | Auth A1 | [ ] | Customers A and B, each with a private PDF | A downloads A's PDF | File returned | | | NOT RUN | Yes |
| C2 | Auth A2 / Threat 1 | [ ] | Same as C1 | B requests A's file by URL/ID | Denied; no file content | | | NOT RUN | Yes |
| C3 | Auth A3 | [ ] | A signed in, holding a download link | Remove A's access, reuse session + link | Denied | | | NOT RUN | Yes |
| C4 | Security S1/S2 | [ ] | Signed-in customer | Send profile update with extra `role=admin` | Role unchanged | | | NOT RUN | Yes |
| C5 | Security S4 | [ ] | Production build | Search frontend bundle for secret keys | None found | | | NOT RUN | Yes |
| C6 | Security S5 | [ ] | Signed-in customer | Upload wrong type and oversize file | Both rejected | | | NOT RUN | No |
| C7 | Data D1 | [ ] | Signed out | Open raw storage URL of a private file | Denied | | | NOT RUN | Yes |
| C8 | Data D4 | [ ] | Fresh log | Log in + upload, inspect logs | No passwords, tokens or file contents | | | NOT RUN | Yes |
| C9 | Data deletion | [ ] | Customer with a PDF | Delete PDF; try old link and preview | Both gone; backup expiry recorded | | | NOT RUN | No |
| C10 | Auth recovery | [ ] | Test account | Run password reset end-to-end | Works; token single-use and expires | | | NOT RUN | Yes |

## Before release

- [ ] Another person could follow every step without guessing.
- [ ] Each result names the tested version and links to evidence (screenshot, log, test output).
- [ ] All launch-blocking failures are fixed and retested.
