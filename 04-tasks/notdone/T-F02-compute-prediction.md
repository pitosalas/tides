# Tasks for Feature F02 — Compute Harmonic Tide Prediction

## T01 — Build constituent speed lookup table
\*\*Status\*\*: done
**Description**: In `src/tides/speeds.py`, define `SPEEDS: dict[str, float]` mapping all 37 constituent names to angular speed in degrees/hour. Values from spec.md. Any constituent name not in table raises `KeyError`.

## T02 — Implement harmonic superposition engine
\*\*Status\*\*: done
**Description**: In `src/tides/predict.py`, implement `compute_height(constituents, t_hours) -> float` where `t_hours` is hours since J2000.0 epoch (2000-01-01 00:00 UTC). Formula: `Z0 + Σ Aᵢ * cos(ωᵢ * t - φᵢ)` where angles in degrees. Skip constituents with amplitude == 0 or name not in SPEEDS.

## T03 — Implement hourly time series generator
\*\*Status\*\*: done
**Description**: In `predict.py`, implement `hourly_series(constituents, start_utc, end_utc) -> list[tuple[datetime, float]]`. Generates one (datetime, height_ft) tuple per hour from start to end inclusive. Datetimes are UTC-aware.

## T04 — Fetch datum offset (Z0) from NOAA
\*\*Status\*\*: done
**Description**: In `noaa.py`, add `fetch_datum_offset(station_id) -> float` that fetches `https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/{id}/datums.json` and returns the MSL-to-MLLW offset in feet (datum name "MLLW", value relative to MSL). Cache alongside harcon JSON.

## T05 — Wire up `tides predict` CLI command
\*\*Status\*\*: done
**Description**: In `cli.py`, add `predict` subcommand with `--station`, `--start` (YYYY-MM-DD), `--end` (YYYY-MM-DD) options. Print CSV to stdout: `datetime_utc,predicted_ft`.

## T06 — Write unit tests
\*\*Status\*\*: done
**Description**: `tests/test_predict.py`. Test: `compute_height` with single constituent returns known value; `hourly_series` returns correct count of rows for date range; all heights within plausible Boston range (-3 to 13 ft) for a 7-day window; constituent with amplitude 0 does not raise.
