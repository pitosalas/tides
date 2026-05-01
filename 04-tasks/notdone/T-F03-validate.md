# Tasks for Feature F03 — Validate Prediction Against NOAA

## T01 — Implement comparison function
**Status**: not done
**Description**: In `src/tides/validate.py`, implement `compare(ours: list[tuple[datetime, float]], noaa: list[dict]) -> dict` that aligns both series by datetime, computes per-point error, returns `{rms, max_error, n_points, passed}` where `passed = rms < 0.1`.

## T02 — Wire up `tides validate` CLI command
**Status**: not done
**Description**: In `cli.py`, add `validate` subcommand with `--station`, `--start`, `--end`. Fetch constituents + datum, run `hourly_series`, fetch NOAA official predictions, call `compare`, print results table.

## T03 — Write unit tests
**Status**: not done
**Description**: `tests/test_validate.py`. Test: identical series → rms=0 passed=True; series offset by 0.05 ft → rms≈0.05 passed=True; series offset by 0.2 ft → passed=False; mismatched datetime keys raise or are skipped cleanly.
