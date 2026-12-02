# Thalassa

![Roman mosaic of Thalassa, personification of the sea, from Antioch (Hatay Archaeology Museum)](docs/images/thalassa-mosaic.jpg)

*Thalassa, the Greek personification of the sea. A Roman-period mosaic
from Antioch, held at the Hatay Archaeology Museum. The project's
namesake.*

An open attempt to forecast water level at one NOAA tide gauge.
**Virginia Key, FL (station 8723214)** - and see whether a simple model
that learns from weather beats NOAA's plain harmonic tide prediction.

**This is experimental research, not an official flood warning.**
Do not use it to make safety decisions. For official alerts, use NOAA/NWS.

## Goal

Show, in public, over four weeks, whether a simple residual model
forecasts water level more accurately than NOAA's harmonic prediction
alone. A negative result gets published too.

The full plan is in [`docs/poc-plan.md`](docs/poc-plan.md). The
research behind it - similar tide-forecasting work from other
regions, and the gauge comparison - is in
[`docs/research-notes.md`](docs/research-notes.md).

## Status

Week 1 of 4. Repo scaffolded and pushed. Station chosen (Virginia Key).
Next: pull real gauge data and NOAA's harmonic predictions, plot them,
log any gaps (Step 2). See [`MISTAKES.md`](MISTAKES.md) for the running
log of what went wrong.

## Project layout

```
src/thalassa/     Shared, tested code: data pulls, scoring, features.
notebooks/        Exploratory work. Colab- and Kaggle-ready.
tests/            pytest suite for src/thalassa.
data/             Local data cache (git-ignored; see data/README).
scorecard/        Generated charts and scorecard tables.
docs/             The gated POC plan and other write-ups.
```

Exploration happens in notebooks. Once something there works, it moves
into `src/thalassa` with a test.

## Running it

### Locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

### In Colab or Kaggle

Open `notebooks/00_pull_data.ipynb` directly in Colab or Kaggle. The
first cell installs this package from GitHub, so no local setup is
required.

### Which one to use

The model work in this POC (linear regression, gradient boosting) runs
fine on a laptop CPU — no GPU needed. Local VS Code is the primary way
to work on this repo: it matches the test suite, linting, and CI setup
below. Colab/Kaggle are there for zero-setup sharing, and become the
better choice if a later project in the trilogy needs a free GPU (deep
learning, computer vision). Either way, pulling data requires open
internet access to NOAA's API — it will not run inside a
network-restricted sandbox.

## Code style

Python, PEP 8. Four tools enforce it, pinned in `pyproject.toml` under
`[project.optional-dependencies].dev` and run in CI on every push (see
`.github/workflows/ci.yml`):

- **ruff** for linting and import sorting (`ruff check .`)
- **black** for formatting (`black .`)
- **mypy** for type checking (`mypy src`)
- **pytest** for tests, with coverage (`pytest`)

## License

MIT — see `LICENSE`.
