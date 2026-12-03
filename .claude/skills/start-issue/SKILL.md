---
name: start-issue
description: Start work on a GitHub Issue on a fresh branch.
argument-hint: <Issue number>
disable-model-invocation: true
---

# Start an Issue

Start work on Issue #$ARGUMENTS:

1. Run `git status`. If there are uncommitted changes, stop and ask what to do with them
2. Switch to `main` and pull the latest changes
3. Create and switch to a branch called `fix-issue-$ARGUMENTS`

Never commit or push.
