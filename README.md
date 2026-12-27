# Data Science Project Template
A simple starting point for data science projects, with a clear folder structure and the essential Python libraries.

## Folder structure
- `data/raw`: original data. Never modify these files.
- `data/processed`: clean data, ready for analysis.
- `notebooks`: exploration and analysis.
- `src`: reusable functions.
- `tests`: tests that check the code works.

## Getting started
```bash
git clone https://github.com/carlosjulian017/ds-template
cd ds-template
make setup
make test
```

`make setup` creates the environment and turns on the pre-commit checks.

## Data
The `data` folders are empty because data is not uploaded to GitHub. Put your files in `data/raw`.
