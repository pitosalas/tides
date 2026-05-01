# Feature F03 — Validate Prediction Against NOAA Official Predictions

**Priority**: High
**Done:** no
**Tasks File Created:** yes
**Tests Written:** no
**Test Passing:** no
**Description**: Fetch NOAA's official hourly predictions for the same date range via the CO-OPS data API. Compare against our computed prediction. Report RMS error and max deviation. Acceptance: RMS < 0.1 ft.

## How to Demo
**Setup**: F01 and F02 complete.

**Steps**:
1. Run `uv run tides validate --station 8443970 --start 2026-05-01 --end 2026-05-07`

**Expected output**: Printed RMS error, max error, and whether acceptance criterion is met.
