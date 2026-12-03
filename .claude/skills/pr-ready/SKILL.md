---
name: pr-ready
description: Check whether the current branch is ready for a pull request. Use before opening a PR.
---

# PR ready?

Check the current branch, **without changing anything**:

1. **Branch**: not on `main`
2. **Checks**: run `pytest` and `ruff check .`
3. **Changed files**: list every file changed compared to `main`, including new files that aren't committed yet
4. **Tests**: flag any change in `tests/` that deletes a test or makes one weaker

End with **Ready** or **Not ready**, and why. Never change files, commit or push.
