#!/usr/bin/env python3
# test_noaa.py — tests for NOAA API client and cache
# Author: Pito Salas and Claude Code
# Open Source Under MIT license

import json
import time
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

import tides.noaa as noaa

SAMPLE_HARCON = {
    "HarmonicConstituents": [
        {"name": "M2", "amplitude": "4.5", "phase_GMT": "109.2"},
        {"name": "S2", "amplitude": "0.68", "phase_GMT": "146.2"},
        {"name": "N2", "amplitude": "1.0", "phase_GMT": "76.7"},
    ]
}


@pytest.fixture()
def tmp_data_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(noaa, "DATA_DIR", tmp_path)
    return tmp_path


def make_mock_response(data: dict) -> MagicMock:
    mock = MagicMock()
    mock.json.return_value = data
    mock.raise_for_status.return_value = None
    return mock


def test_fetch_returns_constituents(tmp_data_dir):
    with patch("tides.noaa.requests.get", return_value=make_mock_response(SAMPLE_HARCON)):
        result = noaa.fetch_constituents("8443970")
    assert len(result) == 3
    assert result[0]["name"] == "M2"


def test_fetch_constituent_fields_are_present(tmp_data_dir):
    with patch("tides.noaa.requests.get", return_value=make_mock_response(SAMPLE_HARCON)):
        result = noaa.fetch_constituents("8443970")
    for item in result:
        assert "name" in item
        assert "amplitude" in item
        assert "phase_GMT" in item
        float(item["amplitude"])
        float(item["phase_GMT"])


def test_cache_written_after_fetch(tmp_data_dir):
    with patch("tides.noaa.requests.get", return_value=make_mock_response(SAMPLE_HARCON)):
        noaa.fetch_constituents("8443970")
    cache_file = tmp_data_dir / "8443970_harcon.json"
    assert cache_file.exists()
    cached = json.loads(cache_file.read_text())
    assert "HarmonicConstituents" in cached


def test_cache_used_on_second_call(tmp_data_dir):
    with patch("tides.noaa.requests.get", return_value=make_mock_response(SAMPLE_HARCON)) as mock_get:
        noaa.fetch_constituents("8443970")
        noaa.fetch_constituents("8443970")
    assert mock_get.call_count == 1


def test_stale_cache_triggers_refetch(tmp_data_dir):
    cache_file = tmp_data_dir / "8443970_harcon.json"
    cache_file.write_text(json.dumps(SAMPLE_HARCON))
    old_mtime = time.time() - (noaa.CACHE_MAX_AGE_DAYS + 1) * 86400
    import os
    os.utime(cache_file, (old_mtime, old_mtime))
    with patch("tides.noaa.requests.get", return_value=make_mock_response(SAMPLE_HARCON)) as mock_get:
        noaa.fetch_constituents("8443970")
    assert mock_get.call_count == 1
