# Feature F04 — Plot Tide Prediction Graph

**Priority**: High
**Done:** no
**Tasks File Created:** no
**Tests Written:** no
**Test Passing:** no
**Description**: Generate a matplotlib graph of predicted tide height over a date range. Overlay our harmonic prediction with NOAA's official prediction as two series. X-axis: date/time (local timezone). Y-axis: water level in feet (MLLW). Save to PNG.

## How to Demo
**Setup**: F01, F02, F03 complete.

**Steps**:
1. Run `uv run tides plot --station 8443970 --start 2026-05-01 --end 2026-05-31 --out tide_may2026.png`
2. Open `tide_may2026.png`

**Expected output**: Graph visually matching NOAA's water levels page for Boston. Two overlapping lines (ours + NOAA official) nearly indistinguishable. X-axis labeled by date, y-axis in feet.
