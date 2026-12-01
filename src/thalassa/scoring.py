"""Score a forecast against NOAA's harmonic baseline, honestly.

Step 3 and Step 6 of the gated plan: compute error against the
baseline, then break it out by lead time and event severity instead of
hiding behind one averaged number.
"""

from __future__ import annotations

import numpy as np
import pandas as pd


def residual(observed: pd.Series, predicted: pd.Series) -> pd.Series:
    """Return ``observed - predicted``, aligned on the shared index."""
    return (observed - predicted).dropna()


def mean_absolute_error(observed: pd.Series, predicted: pd.Series) -> float:
    """Mean absolute error between two aligned series, in the same units."""
    return float(residual(observed, predicted).abs().mean())


def root_mean_squared_error(observed: pd.Series, predicted: pd.Series) -> float:
    """Root mean squared error between two aligned series."""
    err = residual(observed, predicted)
    return float(np.sqrt((err**2).mean()))


def score_by_lead_time(
    observed: pd.Series,
    predicted: pd.Series,
    lead_hours: pd.Series,
    bin_edges: tuple[int, ...] = (0, 6, 12, 24, 48, 72),
) -> pd.DataFrame:
    """Break error out by forecast lead-time bucket.

    This exists specifically so a single flattering average can't hide
    a model that only works a few hours out. See the gated plan's
    "Recipe five" note on reporting by lead time and event severity.

    Args:
        observed: Observed water level, indexed by timestamp.
        predicted: Predicted water level, same index.
        lead_hours: Forecast lead time in hours for each prediction.
        bin_edges: Bucket boundaries, in hours.

    Returns:
        A DataFrame with one row per lead-time bucket and MAE/RMSE
        columns.
    """
    err = residual(observed, predicted)
    buckets = pd.cut(lead_hours.loc[err.index], bins=bin_edges)
    grouped = err.groupby(buckets, observed=True)
    return pd.DataFrame(
        {
            "mae": grouped.apply(lambda s: s.abs().mean()),
            "rmse": grouped.apply(lambda s: np.sqrt((s**2).mean())),
            "n": grouped.size(),
        }
    )
