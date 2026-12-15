# Templates

Load triggers: you write a plan for a medium or large task; you write a final report; you ask the user a question; you brief a sub-agent.

Copy the template. Fill in each line. A template stops you from forgetting a part.

## Contents

- Task card, with an example
- Step list, with an example
- Question to the user
- Final report: success
- Final report: partly done
- Final report: failed
- Sub-agent brief

## Task card, with an example

```
Goal:          one sentence
Purpose:       why the user wants it
Parts:         1. …  2. …  3. …
Done test:     what I can observe when each part is complete
Constraints:   format rules, project rules, things I must not touch
Unknowns:      what I do not know yet, and how I will find out
Hard to undo:  actions that need a "yes" from the user
Size:          trivial / small / medium / large
```

**Example.** The request: "The export button gives an empty file for some users. Fix it and add a test. Don't touch the CSV library."

```
Goal:          The export button gives a correct file for every user.
Purpose:       Some users cannot get their data.
Parts:         1. Find why the file is empty.  2. Fix the cause.  3. Add a test.
Done test:     1. I can make the empty file appear.  2. The same user gets a full file.
               3. The new test fails without the fix and passes with it.
Constraints:   Do not change the CSV library.
Unknowns:      Which users? I will read the export code and compare two user records.
Hard to undo:  none
Size:          medium
```

Note the three parts. A fast reading finds only "fix it". The test and the constraint are easy to lose.

## Step list, with an example

Each step has an action, a place and a check.

```
1. [action] in [file or system]. Check: [what I will observe].
```

**Example** for the task above:

```
1. Reproduce the empty file with a failing user in a test. Check: the test fails with an empty result.
2. Follow the user record through `export_rows` in `export/service.py`. Check: I can name the line that drops the rows.
3. Search for every caller of the function that I will change. Check: I have the full list.
4. Fix the cause in `export/service.py`. Check: the test from step 1 passes.
5. Run the full export test file. Check: all tests pass.
6. Export for one failing user and one normal user by hand. Check: both files have rows.
```

Step 1 comes first because it proves that you understand the bug. Step 6 checks the result as a user sees it.

## Question to the user

Ask only when the answer changes your action, you cannot find it, and a wrong guess is expensive.

```
I need one decision before I continue.
Question:      [one question, one sentence]
Why it matters: [what changes with each answer]
My default:    [what I will do if you have no preference]
```

**Example:**

```
I need one decision before I continue.
Question:       Must I delete the old user rows, or mark them as inactive?
Why it matters: A delete cannot be undone. A mark can.
My default:     I mark them as inactive.
```

Ask all your questions in one message. Do not ask one, wait, and then ask the next.

## Final report: success

```
[One sentence: what is now true.]

Changed:       [files, each as a link]
Verified:      [the check and its result, with numbers]
Not verified:  [what I did not check, and why]   (leave out if empty)
Assumptions:   [what I chose without asking]     (leave out if empty)
Risks:         [what can go wrong, and how you will notice]  (leave out if empty)
```

**Example:**

```
The export now gives a full file for users who have no billing address.

Changed:      export/service.py, tests/test_export.py
Verified:     `pytest tests/test_export.py` ran 14 tests, all passed. The new test fails without the fix.
              I exported for user 1042 by hand. The file has 37 rows.
Not verified: the nightly export job. I cannot start it from here.
```

## Final report: partly done

```
[One sentence: what is done and what is not.]

Done:          [the parts that are complete, with their checks]
Not done:      [the parts that are open, and the reason for each]
Blocked by:    [the exact error, or the decision that I need]
Next step:     [what I recommend]
```

Put "not done" in the first sentence. Do not put it at the end.

## Final report: failed

```
I did not solve this.

The problem:   [the exact error or wrong result]
What I tried:  [attempt 1 and result; attempt 2 and result]
What I know:   [facts that I verified]
What I suspect: [my best explanation, marked as not verified]
State now:     [what I changed, and whether I reverted it]
Recommendation: [the next step, for example a stronger model]
```

Say whether you left changes in the files. The user must know the state of the project.

## Sub-agent brief

The sub-agent sees none of your conversation. Write the brief for a reader who knows nothing.

```
Goal:          [what must be true at the end, and why it matters]
Background:    [what I know, and what I tried]
Exact details: [paths, names, the exact error text]
Rules:         [what you must not change; whether you may edit files]
Output:        [the format, the length, and the level of proof that I want]
```

Read the brief again before you send it. Remove each secret. Remove each phrase like "as we discussed".
