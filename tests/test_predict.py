#!/usr/bin/env python3
# test_predict.py — tests for harmonic tide prediction engine
# Author: Pito Salas and Claude Code
# Open Source Under MIT license

import math
from datetime import datetime, timezone

import tides.predict as predict_mod

BOSTON_Z0 = 5.20
START = datetime(2026, 5, 1, 0, 0, tzinfo=timezone.utc)

BOSTON_CONSTITUENTS = [
    {"name": "M2",  "amplitude": "4.5",  "phase_GMT": "109.2"},
    {"name": "S2",  "amplitude": "0.68", "phase_GMT": "146.2"},
    {"name": "N2",  "amplitude": "1.0",  "phase_GMT": "76.7"},
    {"name": "K1",  "amplitude": "0.47", "phase_GMT": "205.6"},
    {"name": "O1",  "amplitude": "0.38", "phase_GMT": "187.1"},
]


def test_hourly_series_row_count():
    end = datetime(2026, 5, 7, 23, 0, tzinfo=timezone.utc)
    series = predict_mod.hourly_series(BOSTON_CONSTITUENTS, BOSTON_Z0, START, end)
    assert len(series) == 7 * 24


def test_hourly_series_boston_range():
    end = datetime(2026, 5, 7, 23, 0, tzinfo=timezone.utc)
    series = predict_mod.hourly_series(BOSTON_CONSTITUENTS, BOSTON_Z0, START, end)
    heights = [h for _, h in series]
    assert min(heights) > -3.0
    assert max(heights) < 13.0


def test_hourly_series_datetimes_are_utc():
    end = datetime(2026, 5, 1, 3, 0, tzinfo=timezone.utc)
    series = predict_mod.hourly_series(BOSTON_CONSTITUENTS, BOSTON_Z0, START, end)
    for dt, _ in series:
        assert dt.tzinfo is not None


def test_zero_amplitude_skipped():
    constituents = [{"name": "M2", "amplitude": "0.0", "phase_GMT": "0.0"}]
    end = datetime(2026, 5, 1, 1, 0, tzinfo=timezone.utc)
    series = predict_mod.hourly_series(constituents, 5.0, START, end)
    for _, h in series:
        assert abs(h - 5.0) < 1e-9


def test_unknown_constituent_skipped():
    constituents = [{"name": "FAKE99", "amplitude": "1.0", "phase_GMT": "0.0"}]
    end = datetime(2026, 5, 1, 1, 0, tzinfo=timezone.utc)
    series = predict_mod.hourly_series(constituents, 5.0, START, end)
    for _, h in series:
        assert abs(h - 5.0) < 1e-9


def test_single_m2_plausible_range():
    constituents = [{"name": "M2", "amplitude": "1.0", "phase_GMT": "0.0"}]
    end = datetime(2026, 5, 1, 12, 0, tzinfo=timezone.utc)
    series = predict_mod.hourly_series(constituents, 0.0, START, end)
    heights = [h for _, h in series]
    assert min(heights) >= -1.001
    assert max(heights) <= 1.001
