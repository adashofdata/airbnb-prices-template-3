# Chicago Airbnb Prices

What do Chicago Airbnb listings cost per night?

This project cleans Chicago Airbnb listings, adds a few useful columns, prints a summary and saves a chart.

## Expected Results

`python main.py` should print:
```
Loaded 3000 listings from data/raw
2556 listings left after cleaning prices
347 listings have a shared bathroom
Median price per guest: $52
Saved clean data to data/processed
Chart says the median Private room costs $81
Saved chart to outputs
```

## Setup

conda:
```
conda env create -f environment.yml
conda activate airbnb_prices
```

venv:
```
python3.14 -m venv .venv       # Windows: py -3.14 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## How to Run

`python main.py` cleans the raw data, prints a summary and saves a chart to `outputs/`

## How to Test

Run these from the project folder before every commit:

```
pytest            # run all the tests in tests/
ruff check .      # check code style (settings in ruff.toml)
ruff format .     # fix code layout
```

GitHub runs `pytest` and `ruff check .` again on every pull request (see `.github/workflows/ci.yml`).

## Project Structure

```
airbnb-prices/
├── README.md
├── CLAUDE.md                 # project notes Claude reads at the start of every session
├── .claude/                  # the team's Claude Code setup (committed)
│   ├── settings.json         # hooks
│   ├── hooks/                # scripts that run automatically (guard.py, format_python.py)
│   └── skills/               # team workflows (/data-check, /start-issue, /failing-test, /pr-ready)
├── environment.yml / requirements.txt
├── pytest.ini                # test settings
├── ruff.toml                 # code style settings
├── .github/workflows/ci.yml  # checks GitHub runs on every pull request
├── data/
│   ├── raw/                  # original data, never edit
│   └── processed/            # created by main.py
├── src/
│   ├── cleaning.py           # load + clean prices
│   ├── features.py           # shared bathroom column
│   ├── pricing.py            # price per guest
│   └── plotting.py           # chart
├── tests/                    # one test file per src file, plus test_guard.py for the guard hook
├── main.py                   # runs the full pipeline
└── outputs/                  # created by main.py
```

## Data

`data/raw/airbnb_listings.csv` is a random sample of 3,000 Chicago listings from the 19 September 2026 snapshot by [Inside Airbnb](https://insideairbnb.com/get-the-data/), used under the [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/). Only listing details are included (no host names).
