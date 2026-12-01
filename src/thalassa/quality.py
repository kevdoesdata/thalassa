"""Clean raw NOAA rows and flag data-quality problems.

Step 2 of the gated plan: before anything gets modeled, the raw pull
needs its timestamps and values parsed, and any gaps or suspicious
jumps written down — not quietly interpolated away.
"""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd


def to_timeseries(raw: pd.DataFrame, value_column: str = "v") -> pd.Series:
    """Convert a raw NOAA rows DataFrame into a clean, indexed Series.

    NOAA returns timestamps as strings in column ``"t"`` and values as
    strings in `value_column` (``"v"`` for both water_level and
    predictions). Both need parsing before anything numeric can be done.

    Args:
        raw: DataFrame as returned by ``thalassa.data._fetch``.
        value_column: Name of the column holding the numeric reading.

    Returns:
        A float Series indexed by timestamp, sorted ascending, with any
        duplicate timestamps dropped (keeping the first occurrence).
    """
    if raw.empty:
        return pd.Series(dtype=float)

    timestamps = pd.to_datetime(raw["t"])
    values = pd.to_numeric(raw[value_column], errors="coerce")
    series = pd.Series(values.to_numpy(), index=timestamps, name=value_column)
    return series.sort_index()[~series.index.duplicated(keep="first")]


@dataclass(frozen=True)
class GapReport:
    """A summary of missing-data gaps found in a time series."""

    expected_interval: pd.Timedelta
    gap_count: int
    total_missing_points: int
    largest_gap: pd.Timedelta

    def __str__(self) -> str:
        """Human-readable one-line summary, suitable for a log entry."""
        return (
            f"{self.gap_count} gap(s), {self.total_missing_points} missing "
            f"point(s) total, largest gap {self.largest_gap}"
        )


def find_gaps(series: pd.Series, expected_interval: pd.Timedelta) -> GapReport:
    """Find missing-data gaps in a timestamp-indexed series.

    Args:
        series: A Series indexed by timestamp (see ``to_timeseries``).
        expected_interval: The spacing the data *should* have, e.g.
            ``pd.Timedelta(hours=1)`` for hourly readings.

    Returns:
        A ``GapReport`` describing how many gaps there are and how bad
        the worst one is. An empty series reports zero gaps — there is
        nothing to compare, so "no gaps found" would be misleading;
        callers should check ``series.empty`` separately.
    """
    if series.empty or len(series) < 2:
        return GapReport(expected_interval, gap_count=0, total_missing_points=0,
                          largest_gap=pd.Timedelta(0))

    deltas = series.index.to_series().diff().dropna()
    gaps = deltas[deltas > expected_interval]

    # How many expected readings fit inside each gap, minus the one
    # reading that starts it — that's how many points are actually missing.
    missing_points = int(sum((gap / expected_interval) - 1 for gap in gaps))

    return GapReport(
        expected_interval=expected_interval,
        gap_count=len(gaps),
        total_missing_points=missing_points,
        largest_gap=gaps.max() if not gaps.empty else pd.Timedelta(0),
    )
