# Thalassa

An open, honest attempt to forecast water level at one NOAA tide gauge —
**Virginia Key, FL (station 8723214)** — and see whether a simple model
that learns from weather can beat NOAA's plain harmonic tide prediction.

**This is experimental research, not an official flood warning.**
Do not use it to make safety decisions. For official alerts, use NOAA/NWS.

## Goal

Show, in public and on a four-week clock, whether a simple residual
model forecasts water level more accurately than NOAA's harmonic
prediction alone. Success is an honest scorecard, not a win — a
negative result is still a publishable result.

The full gated plan, with every step, time estimate, and cut order, is
in [`docs/poc-plan.md`](docs/poc-plan.md).

## Status

Week 0 of 4. Station chosen. Baseline not yet built. See
[`MISTAKES.md`](MISTAKES.md) for the running honest log.

## Project layout

```
src/thalassa/     Shared, tested code: data pulls, scoring, features.
notebooks/        Exploratory work. Colab- and Kaggle-ready.
tests/            pytest suite for src/thalassa.
data/             Local data cache (git-ignored; see data/README).
scorecard/        Generated charts and scorecard tables.
docs/             The gated POC plan and other write-ups.
```

Exploration happens in notebooks. Once something there is settled, it
gets promoted into `src/thalassa` with a test — notebooks are for
figuring things out, not where the project's logic should permanently
live.

## Running it

### Locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

### In Colab or Kaggle

Open `notebooks/00_pull_data.ipynb` directly in Colab or Kaggle — the
first cell installs this package straight from GitHub, so no local
setup is required. See the notebook's own first cell for details.

## Code style

Python, PEP 8, enforced rather than just hoped for:

- **ruff** for linting + import sorting (`ruff check .`)
- **black** for formatting (`black .`)
- **mypy** for type checking (`mypy src`)
- **pytest** for tests, with coverage (`pytest`)

All three are pinned in `pyproject.toml` under `[project.optional-dependencies].dev`,
and run in CI on every push (see `.github/workflows/ci.yml`).

## License

MIT — see `LICENSE`.
