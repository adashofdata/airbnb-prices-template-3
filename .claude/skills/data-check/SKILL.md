---
name: data-check
description: Quick health check of a data file before cleaning or analysis. Use when someone loads a new CSV, or asks what's in a dataset.
argument-hint: <path to a data file>
---

# Data check

Do a health check of the data file `$ARGUMENTS` with pandas. Never change the file.

Report, in this order:

1. **Size**: rows and columns
2. **Columns**: name, dtype, and one example value for each
3. **Missing values**: count and percent per column (only columns that have some)
4. **Duplicates**: number of fully duplicated rows

Finish with the **3 most important things to clean**, as a short list.
