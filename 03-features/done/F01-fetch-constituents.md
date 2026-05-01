# Feature F01 — Fetch Harmonic Constituents from NOAA API

**Priority**: High
**Done:** yes
**Tasks File Created:** yes
**Tests Written:** yes
**Test Passing:** yes
**Description**: Fetch the 37 harmonic constituents for a given station ID from the NOAA CO-OPS mdapi endpoint. Parse and return structured data (name, amplitude, phase_GMT). Cache to local JSON to avoid repeated network calls.

## How to Demo
**Setup**: Internet connection. Station ID 8443970.

**Steps**:
1. Run `uv run tides fetch --station 8443970`
2. Inspect printed table of constituents

**Expected output**: Table of 37 rows with name, amplitude (ft), phase (degrees GMT). JSON cache written to `data/8443970_harcon.json`.
