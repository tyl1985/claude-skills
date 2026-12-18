# Threat Model.md

> Practical ways someone could misuse this app, and what we will do about each.
> Describe *this* app's risks, not generic attack names. Start with the three most important realistic scenarios and add more as the app grows.

## System overview

- **Browser / client:** [what runs there; what it can be trusted with (nothing)]
- **Server / API:** [main endpoints and jobs]
- **Data storage:** [DB, file storage, caches, backups]
- **External services:** [payments, email, AI, analytics…]
- **Important actions:** [upload, download, invite, pay, delete, admin changes]

## Top scenarios

For each: who could do what, what must be true for it to work, the harm, the protection, and a test.

### 1. [Scenario name — e.g. Reading another customer's file]
- **Who / what:** A signed-in customer changes a file ID in a download request.
- **Preconditions:** File IDs are guessable or visible; server trusts the ID without an ownership check.
- **Harm:** Exposure of another customer's private documents.
- **Protection:** Server checks ownership before returning the file.
- **Test:** Repeat the request as the wrong customer; expect denial and no content.

### 2. [Scenario name]
- **Who / what:**
- **Preconditions:**
- **Harm:**
- **Protection:**
- **Test:**

### 3. [Scenario name]
- **Who / what:**
- **Preconditions:**
- **Harm:**
- **Protection:**
- **Test:**

## Risk table

**Type:** *Possible* = plausible risk not yet confirmed · *Found* = weakness actually seen in code/config.
A protection is not marked DONE until it has been checked.

| Risk | Type | Why it matters | Protection | Test | Owner | Status |
|------|------|----------------|------------|------|-------|--------|
| Cross-customer file access via changed ID | Possible | Private data leak | Ownership check on download route | Two-account test (Auth.md A2) | [name] | PROPOSED |
| [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |

## Changes needed in other documents

- [ ] [e.g. "Add rule S8 to Security.md: download links expire after 5 minutes."]
