# Pinejot triage

Command-line triage for Pinejot issue reports. Keyword rules label each
issue with a type, a priority and a component.

## Setup

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e . -r requirements-dev.txt
```

## Usage

```bash
triage doctor
triage list
triage show 14
triage label 14
triage duplicates 14
triage report
triage export -o open.csv
```

Run the tests with `pytest` and the type check with `mypy`.
