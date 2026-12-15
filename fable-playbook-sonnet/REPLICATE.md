# How to replicate the fable-playbook-sonnet skill

This guide has two parts.
Part A copies the finished skill to another machine or project.
Part B shows how to build your own playbook skill with the same method.

A skill is a folder of instructions that Claude Code loads when a task needs them.

## What the skill contains

```
fable-playbook-sonnet/
├── SKILL.md                  The core. Claude reads it on every task.
├── REPLICATE.md              This guide.
└── references/
    ├── planning.md           Planning in depth. Claude loads it for large or unclear tasks.
    ├── verification.md       Checks by task type. Claude loads it when it chooses checks.
    ├── escalation.md         When and how to hand a task to a stronger model.
    ├── templates.md          Task card, step list, question and report templates.
    └── mistakes.md           47 common mistakes. Claude loads it at the pre-flight check.
```

Claude Code handles the parts in different ways:

| Part | When Claude Code loads it | Cost |
|---|---|---|
| `name` and `description` in `SKILL.md` | At the start of every session | A few lines, always |
| The body of `SKILL.md` | When Claude invokes the skill | The full file, each time |
| Files in `references/` | When Claude reads them | Only when a trigger applies |

This split is the reason for the five reference files. The core stays short. The depth costs nothing until a task needs it.

## Part A: Copy the finished skill

### Step 1: Put the folder in a skills location

Claude Code looks for skills in two places.

| Scope | Location | Who gets the skill |
|---|---|---|
| Personal | `~/.claude/skills/fable-playbook-sonnet/` | You, in every project on this machine |
| Project | `<project>/.claude/skills/fable-playbook-sonnet/` | Everyone who opens that project |

On Windows, `~` is `C:\Users\<your name>`.

Look at the target first. If a `fable-playbook-sonnet` folder is already there, compare it before you replace it.

Run one of these commands from the folder that contains `fable-playbook-sonnet`.

Git Bash, macOS or Linux:

```bash
mkdir -p ~/.claude/skills && cp -r fable-playbook-sonnet ~/.claude/skills/
```

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null; Copy-Item -Recurse -Force fable-playbook-sonnet "$HOME\.claude\skills\"
```

For a project, replace `~/.claude/skills` with `.claude/skills` inside the project folder.

### Step 2: Make Claude use it on every task

The description tells Claude to load the skill on every task. A description is a request, not a guarantee.
For a firm rule, add this block to your instructions file.

- For all projects: `~/.claude/CLAUDE.md`
- For one project: `CLAUDE.md` in the project root

```markdown
# fable-playbook-sonnet
- At the start of every task, invoke the `fable-playbook-sonnet` skill and follow it.
- Run its pre-flight check before you say that work is done.
- If the skill does not load, say so in one line before the answer.
```

If you also have the `fable-playbook` skill for Claude Opus, use this block. It selects the skill by model.

```markdown
# fable-playbook
- At the start of every task, invoke one playbook skill and follow it.
- If you are a Claude Sonnet model or a Claude Haiku model, invoke `fable-playbook-sonnet`.
- If you are any other model, invoke `fable-playbook`.
- Run the pre-flight check of that skill before you say that work is done.
- If the skill does not load, say so in one line before the answer.
```

Take a backup of `CLAUDE.md` before you edit it.

### Step 3: Select the model

The playbook is written for Claude Sonnet. Select the model in one of these ways:

- In the desktop app, use the model selector.
- In a terminal, start Claude Code with `claude --model sonnet`.

The playbook also suits other fast models, such as Claude Haiku. For Claude Opus, use the `fable-playbook` skill.

### Step 4: Check that it works

A session reads its skill list when it starts. Start a new session after you install the skill.

1. Start a new Claude Code session.
2. Type `/fable-playbook-sonnet`. Claude must load the skill and name it.
3. Give a small real task. Example: "Add a `--version` flag to this script."
4. Look for these signs in the answer:
   - Claude states the goal or an assumption before it changes anything.
   - Claude runs a check after the change.
   - The report separates what Claude verified from what it did not verify.

If step 2 fails, check these three things:
- The folder name is `fable-playbook-sonnet`, and it equals the `name` value in `SKILL.md`.
- The file name is `SKILL.md`, in capital letters.
- The first line of `SKILL.md` is `---`, with no blank line or other character before it.

### Step 5: Share it

To give the skill to another person, send the whole folder. Do not send `SKILL.md` alone.
Without the `references` folder, the skill loads but its five pointers lead nowhere.

A zip file of the folder is the simplest package. Run one of these commands from the folder that contains `fable-playbook-sonnet`.

Windows (PowerShell or Command Prompt):

```powershell
tar -a -c -f fable-playbook-sonnet.zip fable-playbook-sonnet
```

macOS or Linux:

```bash
zip -r fable-playbook-sonnet.zip fable-playbook-sonnet
```

Do not run the `tar` command in Git Bash. The `tar` in Git Bash writes a tar file, not a zip file.

Do not use `Compress-Archive` in Windows PowerShell 5.1. It writes backslash paths into the zip file, and those paths break on macOS and Linux.

The other person unpacks the zip file and follows Part A.

## Part B: Build your own playbook with the same method

Use this part to make a playbook for another model, another team or another kind of work.

### Step 1: Get the raw material from the stronger model

Give the stronger model this request. It is the request that produced this skill.

> Tomorrow a cheaper model takes over from you. Write a playbook for that model: how you plan a task before you start, how you break it into steps, how you check your own work before you say it's done, and the mistakes to watch for. Save it as a skill that the model follows on every task.

Add your own context to make the result more specific:
- The kind of work that you do most (code, server work, writing, analysis).
- The mistakes that you saw the cheaper model make.
- The rules that you already have in `CLAUDE.md`.

### Step 2: Use the same structure

| Section in `SKILL.md` | What it gives the model |
|---|---|
| Three habits | The short version that the model keeps under pressure |
| Task card | A form that makes the model number each part of the request |
| Choose the size | A rule against too little and too much work, with numbers |
| Hard limits | Seven limits that the model must not cross |
| When to escalate | The signs that a task needs a stronger model |
| One section for each phase | The actions, each with its reason |
| Safety rules | The actions that need a "yes" from the user |
| Long tasks | Rules for memory, notes and sub-agents |
| Pre-flight check | Twelve questions that the model answers before it says "done" |
| Reference files | Pointers, each with a clear load trigger |

### Step 3: Write the frontmatter correctly

`SKILL.md` starts with a block between two `---` lines.

```yaml
---
name: my-playbook
description: "What the skill does. When Claude must load it. When Claude can skip it."
---
```

Rules for this block:
- `name` uses lower-case letters, digits and hyphens. It equals the folder name.
- `description` stays below 1024 characters.
- Put the `description` value in double quotes. A colon followed by a space breaks an unquoted value.
- Write the load conditions into the description. Claude sees only the description when it decides to load the skill.

### Step 4: Follow these writing rules

1. **Give the reason with each rule.** A model that knows the reason can handle a case that the rule did not name.
2. **Use short, direct sentences.** One idea in each sentence.
3. **Use the same word for the same thing.** Do not switch between "step", "stage" and "task" for one idea.
4. **Give examples.** A rule with an example gets followed more often than a bare rule.
5. **Keep the core below about 300 lines.** Claude reads it on every task. Move depth to `references/`.
6. **Give each pointer a trigger.** Write "load X when Y". A pointer with no trigger gets skipped.
7. **End with a check list.** Rules in the text get forgotten during the work. A check list at the end catches them.
8. **Say that the user's instructions win.** The playbook is a default, not an override.

### Step 5: Test it before you rely on it

1. Install it (Part A, steps 1 and 2).
2. Run three real tasks with the cheaper model: one small, one medium, one that has a trap.
   A good trap is a bug with an obvious wrong fix, or a request with two readings.
3. Compare the results with the stronger model's results on the same tasks.
4. For each gap, find the missing or weak rule. Change that rule.

### Step 6: Keep it current

- When the model makes the same mistake twice, add the mistake to `references/mistakes.md`.
- When a rule never changes the model's behaviour, remove the rule.
- Increase `version` in the frontmatter with each change.
- Edit one copy only. Then copy that folder to each install location again.
- Start a new session after each change. A running session can keep the old text.

## Quick reference

| Question | Answer |
|---|---|
| Where does the skill live? | `~/.claude/skills/fable-playbook-sonnet/` or `<project>/.claude/skills/fable-playbook-sonnet/` |
| Which file is required? | `SKILL.md`, with `name` and `description` |
| How do I force it on every task? | Add the block from Part A, step 2 to `CLAUDE.md` |
| How do I check it? | New session, then type `/fable-playbook-sonnet` |
| How do I share it? | Send the whole folder as a zip file |
