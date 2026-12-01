"""Tests for thalassa.quality."""

from __future__ import annotations

import pandas as pd

from thalassa.quality import find_gaps, to_timeseries


def test_to_timeseries_parses_and_sorts() -> None:
    raw = pd.DataFrame(
        {"t": ["2026-01-01 01:00", "2026-01-01 00:00"], "v": ["1.2", "1.0"]}
    )
    series = to_timeseries(raw)
    assert list(series.to_numpy()) == [1.0, 1.2]
    assert series.index.is_monotonic_increasing


def test_to_timeseries_handles_empty_input() -> None:
    assert to_timeseries(pd.DataFrame()).empty


def test_find_gaps_detects_a_missing_hour() -> None:
    # 00:00, 01:00, then a jump straight to 03:00 - one hour missing.
    index = pd.to_datetime(["2026-01-01 00:00", "2026-01-01 01:00", "2026-01-01 03:00"])
    series = pd.Series([1.0, 1.1, 1.3], index=index)

    report = find_gaps(series, expected_interval=pd.Timedelta(hours=1))

    assert report.gap_count == 1
    assert report.total_missing_points == 1


def test_find_gaps_on_clean_series_reports_nothing() -> None:
    index = pd.date_range("2026-01-01", periods=5, freq="h")
    series = pd.Series(range(5), index=index, dtype=float)

    report = find_gaps(series, expected_interval=pd.Timedelta(hours=1))

    assert report.gap_count == 0
    assert report.total_missing_points == 0
