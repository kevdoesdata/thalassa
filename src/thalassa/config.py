"""Project-wide constants.

Keep every "which station, which dates, which thresholds" decision in
one place so a notebook, a script, and a scheduled job can't quietly
disagree with each other.
"""

from __future__ import annotations

# NOAA CO-OPS station chosen in Gate 0 (see docs/poc-plan.md, "Station
# Decision"). Long continuous verified record (installed 1994), full
# weather sensor suite, and a public local forecast to compare against.
STATION_ID: str = "8723214"
STATION_NAME: str = "Virginia Key, Biscayne Bay, FL"

# NOAA CO-OPS Data API (datagetter). See:
# https://api.tidesandcurrents.noaa.gov/api/prod/
NOAA_DATAGETTER_BASE_URL: str = "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter"

# Datum used throughout, so every chart and score shares one zero point.
DATUM: str = "MLLW"

# Time zone used in all station requests and internal timestamps.
TIME_ZONE: str = "lst_ldt"
