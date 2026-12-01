"""Shared plotting helpers.

Kept separate from the notebooks so the same chart-building code is
testable and reusable (e.g. by the Step 7 scheduled job), not
copy-pasted between notebook cells.
"""

from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.figure import Figure

from thalassa.config import STATION_NAME


def plot_observed_vs_predicted(
    observed: pd.Series,
    predicted: pd.Series,
    title_suffix: str = "",
) -> Figure:
    """Plot observed water level against NOAA's harmonic prediction.

    This is the Step 2 sanity-check chart: a quick visual answer to
    "does this look like a tide curve, and are there obvious gaps?"

    Args:
        observed: Observed water level, indexed by timestamp (see
            ``thalassa.quality.to_timeseries``).
        predicted: NOAA harmonic prediction, same shape.
        title_suffix: Extra text appended to the chart title, e.g. a
            date range.

    Returns:
        The created Matplotlib ``Figure``, for saving or display.
    """
    fig, ax = plt.subplots(figsize=(10, 4))

    if not observed.empty:
        ax.plot(observed.index, observed.to_numpy(), label="Observed")
    if not predicted.empty:
        ax.plot(predicted.index, predicted.to_numpy(), label="NOAA harmonic prediction")

    ax.set_title(f"{STATION_NAME}{title_suffix}")
    ax.set_ylabel("Water level (m, MLLW)")
    ax.legend()
    fig.tight_layout()
    return fig
