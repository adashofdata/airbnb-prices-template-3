# Chicago Airbnb Prices

Cleans Chicago Airbnb listings, adds a few columns, prints a summary and saves a chart.
A class project: a team of 3-4 students works on it together through GitHub.

## Commands

Run from the project folder, with the environment active (`conda activate airbnb_prices`).

- `python main.py`: run the whole pipeline and print the summary
- `pytest`: run all the tests
- `ruff check .`: check code style
- `ruff format .`: fix formatting

## Project structure

- `data/raw/`: original data
- `src/`: the project code (cleaning, features, pricing, plotting)
- `tests/`: one test file per `src/` file, plus `test_guard.py` for the guard hook
- `main.py`: runs the whole pipeline
- `.claude/`: the team's Claude Code setup (hooks in `.claude/hooks/`, skills in `.claude/skills/`)

## Team rules

<!-- One line per rule: short, specific and checkable. Add yours directly below the last rule. -->
- Run `pytest` and `ruff check .` before every commit
