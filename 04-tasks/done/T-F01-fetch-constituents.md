# Tasks for Feature F01 — Fetch Harmonic Constituents

## T01 — Set up project structure
**Status**: done
**Description**: Create `pyproject.toml` (uv), `src/tides/__init__.py`, `src/tides/cli.py` (Click entry point), `data/` dir with `.gitkeep`. Verify `uv run tides --help` works.

## T02 — Implement NOAA harcon API client
**Status**: done
**Description**: `src/tides/noaa.py` — function `fetch_constituents(station_id: str) -> list[dict]` that GETs `https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/{id}/harcon.json` and returns list of `{name, amplitude, phase_GMT}` dicts.

## T03 — Implement local JSON cache
**Status**: done
**Description**: In `noaa.py`, before hitting network check for `data/{station_id}_harcon.json`. If present and < 30 days old, load from file. After fetch, write to file. Cache miss/hit logged to stderr.

## T04 — Wire up `tides fetch` CLI command
**Status**: done
**Description**: In `cli.py`, add `fetch` subcommand with `--station` option (default `8443970`). Call `fetch_constituents()`, print table (name, amplitude, phase) using `tabulate` or plain formatted print.

## T05 — Write unit tests
**Status**: done
**Description**: `tests/test_noaa.py` — mock HTTP response with sample JSON (use `responses` or `unittest.mock`). Test: correct number of rows returned, amplitude/phase fields present and numeric, cache file written on first call, cache file read on second call without HTTP request.
