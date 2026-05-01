#!/usr/bin/env python3
# test_validate.py — tests for prediction vs NOAA comparison
# Author: Pito Salas and Claude Code
# Open Source Under MIT license

import pytest
from datetime import datetime, timezone

import tides.validate as validate_mod


def make_noaa(pairs: list[tuple[str, float]]) -> list[dict]:
    return [{"t": t, "v": str(v)} for t, v in pairs]


def make_ours(pairs: list[tuple[str, float]]) -> list[tuple[datetime, float]]:
    return [
        (datetime.strptime(t, "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc), v)
        for t, v in pairs
    ]


TIMES = [
    "2026-05-01 00:00",
    "2026-05-01 01:00",
    "2026-05-01 02:00",
    "2026-05-01 03:00",
]
VALUES = [5.0, 7.5, 10.0, 8.0]


def test_identical_series_rms_zero():
    ours = make_ours(list(zip(TIMES, VALUES)))
    noaa = make_noaa(list(zip(TIMES, VALUES)))
    result = validate_mod.compare(ours, noaa)
    assert result["rms"] < 1e-9
    assert result["passed"] is True


def test_constant_offset_small_passes():
    offset = 0.05
    ours = make_ours([(t, v + offset) for t, v in zip(TIMES, VALUES)])
    noaa = make_noaa(list(zip(TIMES, VALUES)))
    result = validate_mod.compare(ours, noaa)
    assert abs(result["rms"] - offset) < 1e-9
    assert result["passed"] is True


def test_constant_offset_large_fails():
    offset = 0.2
    ours = make_ours([(t, v + offset) for t, v in zip(TIMES, VALUES)])
    noaa = make_noaa(list(zip(TIMES, VALUES)))
    result = validate_mod.compare(ours, noaa)
    assert result["passed"] is False


def test_n_points_correct():
    ours = make_ours(list(zip(TIMES, VALUES)))
    noaa = make_noaa(list(zip(TIMES, VALUES)))
    result = validate_mod.compare(ours, noaa)
    assert result["n_points"] == len(TIMES)


def test_no_overlap_raises():
    ours = make_ours([("2026-05-01 00:00", 5.0)])
    noaa = make_noaa([("2026-06-01 00:00", 5.0)])
    with pytest.raises(ValueError):
        validate_mod.compare(ours, noaa)


def test_max_error_correct():
    errors = [0.0, 0.1, 0.05, 0.08]
    ours = make_ours([(t, v + e) for t, v, e in zip(TIMES, VALUES, errors)])
    noaa = make_noaa(list(zip(TIMES, VALUES)))
    result = validate_mod.compare(ours, noaa)
    assert abs(result["max_error"] - 0.1) < 1e-9
