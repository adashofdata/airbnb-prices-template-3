---
name: failing-test
description: Write one failing test for an Issue, before anything is fixed.
argument-hint: <Issue number>
disable-model-invocation: true
---

# Failing test

Write one failing test for Issue #$ARGUMENTS:

1. If you don't have the Issue's title and description yet, ask the user to paste them
2. Find the `src/` file the Issue is about, and its test file in `tests/`
3. Add **one** new test at the bottom of that test file. Use the **Example** from the Issue, with small inline data (not the CSV)

Never change `src/` or an existing test. Never commit or push.
