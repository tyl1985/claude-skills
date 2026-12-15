# Verification in depth

Load triggers: you choose checks for a task type; no automatic test exists; you report on risky work.

## Contents

- What a good check is
- The evidence ladder
- Checks by task type
- When you cannot run the result
- Checks that lie
- How to write the verification part of a report

## What a good check is

A good check has three properties.

1. **It observes the real result.** It runs the code, opens the page or reads the stored value. It does not read your intention.
2. **It can fail.** If the work were wrong, the check would show a different result.
3. **It is independent of the work.** It uses a different path than the code under test, where possible.

Before you trust a check, ask one question: "What would I see if the work were wrong?"
If the answer is "the same thing", the check proves nothing. Choose another check.

## The evidence ladder

Use the highest level that the task allows. State the level in your report.

| Level | Evidence | Strength |
|---|---|---|
| 5 | You used the result as the user does, from start to end | Strongest |
| 4 | An automatic test that covers the change passes, and it failed before the change | Strong |
| 3 | You ran the changed code with real input and read the output | Good |
| 2 | The build, the type check or the linter passes | Weak: it proves form, not behaviour |
| 1 | You read the code again and it looks right | Weakest: you read what you meant to write |

Level 2 and level 1 are not enough for a change in behaviour. Go higher, or say that you did not.

## Checks by task type

### Code change
- Run the tests for the changed code. Then run the wider test suite.
- Run the build and the type check.
- Run the changed path with real input. Include one normal case, one edge case and one bad input.
- Read the full diff. Confirm that each changed line belongs to the request.
- Confirm that new files are in the right place and are included in the build.

### Bug fix
- Confirm that you saw the bug before the fix. Without a "before", you cannot prove an "after".
- Run the exact input from the bug report. Confirm the right output.
- Confirm that the new test fails without the fix. Remove the fix for a moment if that is cheap.
- Search for the same bug in similar code.

### User interface
- Open the page or the screen. Do the action as a user does.
- Check the empty state, the error state and the loading state.
- Check a narrow screen and a wide screen if the layout changed.
- Read the browser console for errors.
- Compare with the real environment. A local preview can differ from the live system in headers, data and permissions.

### Config, server or deploy change
- Check the syntax with the tool's own validator before you apply the change.
- After the change, confirm that the service runs and answers.
- Read the logs from the time of the change. Look for new errors.
- Confirm the new behaviour from outside, as a client does.
- Confirm that the backup exists and that you can read it.

### Data work or analysis
- Check the row counts at each stage. An unexpected count means a wrong join or a wrong filter.
- Check a few records by hand against the source.
- Check the totals against a known number.
- Look at the extremes: the empty values, the largest values and the duplicates.
- State the unit and the time range of each number.

### Writing and documents
- Check each fact, number, name and date against its source.
- Run each command and each code sample that the document gives.
- Open each link and each file path.
- Confirm that the document does what the user asked: the length, the reader, the format, the sections.
- Read the first paragraph alone. It must give the main point.

### Research answers
- Trace each key claim to a source that you read in this session.
- Prefer the primary source over a summary of it.
- Check the date of the source. Old facts about tools, prices and versions are often wrong now.
- Separate what the sources say from what you conclude.
- Say what you could not find.

## When you cannot run the result

Sometimes you have no test environment, no access or no permission. Then do this:

1. Do the strongest check that you can. Examples are a syntax check, a dry run, or a trace by hand with real values.
2. Trace one real input through the code, line by line. Write the value at each step.
3. Tell the user exactly what you did not check, and why.
4. Give the user the command or the steps to check it themselves.

Do not write "this works". Write "I did not run this" and give your reason for confidence.

## Checks that lie

These checks pass when the work is wrong. Know them.

- **The empty result.** A search with no match, a count of zero, or a clean log. The tool may have looked in the wrong place. Confirm with a second method that can see the thing.
- **The summary tool.** A tool that prints one line for a folder, or cuts long output, hides items. Read the full list when the list matters.
- **The test that you wrote after the code.** It can repeat the same mistake as the code. Make it fail once on purpose.
- **The test that does not run.** A wrong name or a wrong folder means the runner skips it. Confirm that the runner lists your test.
- **The cached result.** An old build, an old page or an old process answers instead of the new one. Restart or clear the cache, then check again.
- **The wrong target.** You tested a different file, branch, server or environment than the one you changed. Confirm the path and the host.
- **The check on your own copy.** You compare your output with your own input. Both are yours, so they match. Use a value that only the real system can produce.
- **The agreeing check.** A check that confirms what you expect gets less attention. Give it the same doubt as a check that disagrees.
- **Exit code only.** A command can exit with success and still do the wrong thing. Read the output.

## How to write the verification part of a report

Give three short lists. Leave a list out if it is empty.

**Verified:** each item names the check and the result.
> Verified: `npm test` ran 142 tests, all passed. I opened `/settings` and saved a new value.

**Not verified:** each item names what you skipped and why.
> Not verified: the email step. I have no mail server in this environment.

**Risks:** each item names what can go wrong and how the user will notice.
> Risk: old records have no `timeout` value. The loader uses 30 seconds for them.

Rules for these lists:
- Use the numbers from the tool output. Do not round a failure away.
- If a test fails, show the failing line. Do not describe it as "mostly passing".
- Do not write "should" for something that you ran. Do not write "works" for something that you did not run.
- If you changed a test to make it pass, say so and give the reason.
