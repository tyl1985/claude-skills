---
name: five-security-docs
description: Creates and maintains five security documents for an app (Security.md, Auth.md, Data Security.md, Threat Model.md, Security Checklist.md) in docs/security/, then turns one rule at a time into a tested code change. Use when the user wants security docs, a threat model, an auth/permission plan, a data-protection inventory, a pre-launch security checklist, or to implement and verify a security rule.
---

# Five Security Documents

Help the user write five short, app-specific security documents, then put their rules into practice and prove they work. Writing the files is only step one — the app's code and settings must enforce the rules.

| File | Purpose | Template |
|------|---------|----------|
| `Security.md` | Rules every feature follows (input, secrets, uploads, costly requests, errors) | [templates/Security.md](templates/Security.md) |
| `Auth.md` | Who can do what (login, roles, per-record permissions, account lifecycle) | [templates/Auth.md](templates/Auth.md) |
| `Data Security.md` | What is stored, where every copy lives, who sees it, when it is deleted | [templates/Data Security.md](templates/Data Security.md) |
| `Threat Model.md` | Realistic abuse scenarios, protections, tests, owners | [templates/Threat Model.md](templates/Threat Model.md) |
| `Security Checklist.md` | Runnable pre-launch checks with real results and evidence | [templates/Security Checklist.md](templates/Security Checklist.md) |

Save the finished files in the project at `docs/security/` (in chat, offer each as a downloadable `.md`).

## Ground rules (apply throughout)

- Ask **one question at a time**; explain unfamiliar terms simply. "I don't know" is a fine answer — recommend an option and say why.
- **Never ask for** real passwords, API keys, tokens or customer records.
- **Never claim a control exists** until it has been checked in code or settings. Use VERIFIED / UNVERIFIED / TODO.
- **Never invent test results** or legal deadlines. Unrun checks are NOT RUN; uninspectable settings are BLOCKED.
- Use the user's actual tools and established libraries/providers — no home-grown crypto or auth.
- Name the app's real features, data and endpoints — not generic attack names.
- Draft all five documents **before** implementing changes.

## Step 0 — App brief

Learn what the app does, who uses it, what data it stores, and which tools/services it uses. Summarise as a short app brief, label unknowns, and **wait for the user to confirm** before drafting. If the project is open, read the code to pre-fill answers and ask only what you can't determine.

## Step 1 — Security.md

Ask about forms and API requests, secret keys, uploads (if any), expensive actions and error handling. Write: **Scope, Security rules, Open questions.** Cover server-side input validation, allow-listed writable fields, safe (parameterised) queries, secrets kept out of browser code, upload restrictions, rate limits on costly requests, safe error messages. Every rule states *where it is enforced* and *how to test it*.

## Step 2 — Auth.md

Using the brief and Security.md, ask about login methods, roles, private records, invitations, recovery, and what happens when access is removed. Write: **Login, Permission table, Account and session lifecycle, Open questions.** For each role list view/create/change/delete; say where the server checks permission for each record. Include tests for allowed access, another user's records, and removed access. Mark unverified provider behaviour.

## Step 3 — Data Security.md

Using the brief and Auth.md, ask what is collected, why, where copies go (files, previews, logs, backups, third parties), who can access them and when they're deleted. Write: **Data inventory, Protection rules, Deletion and backups, Open questions.** Each data type gets purpose, location, access rule and retention decision. Use the platform's supported encryption and secret management.

## Step 4 — Threat Model.md

Read the brief and the three documents. Ask about browser, server, storage, external services and important actions. Start with the **three most important realistic abuse scenarios**: who could do what, preconditions, harm, protection, test. Then a table: **Risk, Why it matters, Protection, Test, Owner.** Separate *possible* risks from weaknesses *actually found* in code. Flag changes needed in the other documents and apply them once approved.

## Step 5 — Security Checklist.md

Ask which version and test environment will be used, who runs the checks, and which tools/settings can be inspected. Each item: **owner, setup, action, expected result, actual result, evidence.** Cover allowed and denied access, input checks, secrets, private storage, deletion and recovery. Start every item as NOT RUN; after review use PASS / FAIL / BLOCKED / N/A (with reason). Mark which failures block launch.

## Step 6 — Turn one rule into a working control (repeat per rule)

1. Pick one rule or risk (start with the highest-harm, realistically reachable one from the Threat Model).
2. Read the five documents and the relevant code. Explain what exists, what must change, and how it will be tested.
3. Make a **small, reviewable change** in a test environment with fake accounts/records, using current tools and supported libraries.
4. Test **both** the permitted action and the forbidden/invalid action (e.g. Customer A can download A's PDF; Customer B cannot, even with the URL or ID).
5. Report files changed, checks actually run, results, and anything not verified.
6. Update `Security Checklist.md` with the evidence and update rule statuses.
7. Never expose real secrets, touch production, or mark unrun checks as passed. If a critical change can't be assessed, recommend a developer review before release.

**First win:** two test users can use their own records and cannot access each other's — the rule, the code and the test result all agree.

## Keeping it current

Revisit the documents when users, roles, data types or integrations change. Keep a checklist run with each release so it's clear what was actually tested.

## Running example

A client portal where customers upload private PDFs and each customer may see only their own files. The templates use this example — replace it with the user's real users, data and actions.

---
*Based on the "Five Security Documents Quick Start" guide by MIKENWO. Further reading: OWASP security guidance.*
