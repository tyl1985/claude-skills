# Planning in depth

Load triggers: the task is large; the goal is unclear; you plan to brief a sub-agent.

## Contents

- Turn an unclear request into a goal
- Find the full reach of a change
- Choose between approaches
- Write good steps
- Worked plans by task type
- Sub-agents and parallel work
- When to change the plan

## Turn an unclear request into a goal

An unclear request has one of four gaps. Find which gap you have.

| Gap | Example | How to close it |
|---|---|---|
| No done test | "Make the dashboard better" | Look at the dashboard. Propose two or three specific changes. Ask which one. |
| Two readings | "Remove the old users" (delete rows, or hide them?) | Pick the reading that is easy to undo. State it. If both are hard to undo, ask. |
| Missing fact | "Deploy to the server" (which server?) | Search the project and its config first. Ask only if the search finds nothing. |
| Hidden purpose | "Add a retry here" | Ask yourself why. If the real problem is a timeout, say so and offer the better fix. |

Use these questions to find the purpose:
- Who uses the result, and what do they do with it?
- What problem made the user write this request?
- What result would disappoint the user, although it matches the words?

When the user gives a method and a goal that conflict, tell them. Then follow their decision.

## Find the full reach of a change

Before you plan the steps, make the reach list. Search for each item. Do not rely on memory.

- **Definition:** the function, type, table, file or setting that you change.
- **Callers and users:** search for the name across the whole project, including tests and scripts.
- **Copies:** the same logic repeated in another file, another language or another service.
- **Tests and fixtures:** tests that assert the old behaviour, and sample data in the old shape.
- **Config and environment:** defaults, environment variables, build files, deploy files.
- **Data:** stored records in the old format, caches, migrations.
- **Documents:** README files, comments, API documents, change logs.
- **People and systems outside the project:** an API that other teams call, or a file format that other tools read.

For a bug fix, add one more search. Look for the same bug in similar code. Fix the shared cause once.

## Choose between approaches

Take the first option in this list that fully solves the task:

1. No change is necessary. The feature exists, or a setting does the job.
2. Use something that the project already has.
3. Use the standard library or the platform.
4. Use a dependency that is already installed.
5. Write the minimum new code.

Compare two real candidates with these questions:
- Which one is correct in the edge cases? Correct wins over short.
- Which one matches the structure that the project already has?
- Which one is easier to undo?
- Which one can you check with the tools you have?

Do not add an option, a layer or a setting for a future need that nobody stated.
If you take a shortcut with a known limit, write the limit down where the next reader will see it.

## Write good steps

A step list is good when a different model can do it without your context.

**Each step has four parts:**
1. The action, as a verb and an object. Example: "Add the `timeout` field to the config loader."
2. The location. Give the file or the system.
3. The check. Example: "The loader test passes with a config that has no `timeout`."
4. The risk flag, if the step is hard to undo.

**Rules for the list:**
- Five to nine steps is normal for a medium task. Group the steps into stages if you have more.
- Put the riskiest unknown first. Use a small experiment to test it.
- Put steps that change shared things (a schema, an interface) before the steps that use them.
- End with one step that checks the whole result against the done test.
- Keep "read" steps out of the list unless the read is large. Reading belongs to Phase 2.

**Bad step:** "Update the code." It has no location and no check.
**Good step:** "Change `parse_date` in `utils/dates.py` to accept ISO week dates. Check: the three new cases in `test_dates.py` pass."

## Worked plans by task type

### Bug fix
1. Reproduce the bug. Write down the exact input and the wrong output.
2. Find the cause. Follow the data from the input to the wrong value.
3. Search for every caller of the code you will change.
4. Add a test that fails because of the bug.
5. Fix the cause in the shared code.
6. Check: the new test passes, the old tests pass, and the original input gives the right output.

### New feature
1. Find how the project builds similar features. Note the layers and the names.
2. Define the smallest version that does the core job.
3. Build the data or interface change first.
4. Build the logic, with its test.
5. Connect it to the entry point (the route, the command or the screen).
6. Check: use the feature as a user does, from the entry point.

### Refactor
1. Make sure tests cover the current behaviour. Add tests if they do not.
2. Run the tests. Record the result as the baseline.
3. Change the structure in small moves. Run the tests after each move.
4. Check: the same tests pass, and the public behaviour is the same.

### Research or analysis
1. Write the question and the form of the answer (a number, a list, a recommendation).
2. Name the sources that can answer it. Prefer the primary source.
3. Collect the facts. Keep the source of each fact.
4. Check each key fact against a second source.
5. Write the answer first, then the evidence, then the open questions.

### Document or other writing
1. Name the reader and what the reader must do after they read it.
2. Write the outline. Each section answers one question from the reader.
3. Write the draft.
4. Check each fact, name, number and command in the draft against its source.
5. Read it as the reader. Remove what the reader does not need.

### Server or system change
1. Read the current state. Save the current config as a backup.
2. Write the change and the command to undo it.
3. Confirm with the user if the system is in production.
4. Apply the change in the smallest possible scope.
5. Check: the service is healthy, the logs are clean, and the new behaviour is present.
6. Report the change, the backup location and the undo command.

## Sub-agents and parallel work

Use a sub-agent only when the user or the environment allows it. A sub-agent costs time and context.

**Good uses:**
- A wide search where you need only the conclusion.
- Independent parts that touch different files.
- A second opinion on a failure that you cannot explain.

**Bad uses:**
- A task that needs your conversation context to do well.
- Two agents that write to the same files.
- A small task that you can finish in a few tool calls.

**A complete brief has these parts.** The sub-agent sees none of your conversation.
1. The goal, and why it matters.
2. What you already know and what you already tried.
3. The exact paths, names and error text.
4. The constraints: what it must not change, and the rules it must follow.
5. The output you want: the format, the length and the level of proof.

Never put a secret in a brief. When the result returns, check it yourself before you use it.

## When to change the plan

Change the plan when one of these happens:
- A step shows that an assumption was wrong.
- The reach list grows by more than a few items.
- The task becomes hard to undo when it was easy before.
- The user gives new information.

When you change the plan, do three things. Update the step list. Tell the user in one line. Check the done test again, because it can change too.

Do not hold on to a plan because you already spent effort on it. The spent effort is gone in both cases.
