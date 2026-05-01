# Feature F02 — Compute Harmonic Tide Prediction

**Priority**: High
**Done:** yes
**Tasks File Created:** yes
**Tests Written:** yes
**Test Passing:** yes
**Description**: Given harmonic constituents (amplitude, phase, standard angular speeds), compute predicted water level at any UTC datetime using the superposition formula. Return hourly time series for a date range.

## How to Demo
**Setup**: F01 complete, cached constituents available.

**Steps**:
1. Run `uv run tides predict --station 8443970 --start 2026-05-01 --end 2026-05-07`
2. Inspect CSV output

**Expected output**: CSV with columns `datetime_utc, predicted_ft`. Values should be in range roughly -2 to 12 ft for Boston (MLLW datum).
