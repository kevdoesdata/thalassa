"""Pull raw water-level and prediction data from NOAA's CO-OPS API.

Step 2 of the gated plan lives here: pull gauge observations and NOAA's
harmonic predictions, so the two can be plotted and compared.
"""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd
import requests

from thalassa.config import DATUM, NOAA_DATAGETTER_BASE_URL, STATION_ID, TIME_ZONE


@dataclass(frozen=True)
class DateRange:
    """An inclusive start/end date pair in ``YYYYMMDD`` form."""

    start: str
    end: str


def _fetch(product: str, date_range: DateRange, **extra_params: str) -> pd.DataFrame:
    """Call the NOAA datagetter API and return the raw JSON as a frame.

    Args:
        product: NOAA product name, e.g. ``"water_level"`` or
            ``"predictions"``.
        date_range: Inclusive start/end dates.
        **extra_params: Extra query parameters passed straight through.

    Returns:
        A DataFrame of whatever NOAA returns under the top-level
        ``"data"`` or ``"predictions"`` key.

    Raises:
        requests.HTTPError: If the request fails.
        ValueError: If NOAA returns an error payload instead of data.
    """
    params = {
        "station": STATION_ID,
        "product": product,
        "datum": DATUM,
        "time_zone": TIME_ZONE,
        "units": "metric",
        "format": "json",
        "begin_date": date_range.start,
        "end_date": date_range.end,
        **extra_params,
    }
    response = requests.get(NOAA_DATAGETTER_BASE_URL, params=params, timeout=30)
    response.raise_for_status()
    payload = response.json()

    if "error" in payload:
        raise ValueError(f"NOAA API error for product={product!r}: {payload['error']}")

    rows = payload.get("data") or payload.get("predictions") or []
    return pd.DataFrame(rows)


def fetch_observed_water_level(date_range: DateRange) -> pd.DataFrame:
    """Fetch verified or preliminary observed water level for the station."""
    return _fetch("water_level", date_range)


def fetch_harmonic_prediction(date_range: DateRange) -> pd.DataFrame:
    """Fetch NOAA's harmonic tide prediction for the station.

    This is the Step 3 baseline: everything the model is judged against.
    """
    return _fetch("predictions", date_range, interval="h")
