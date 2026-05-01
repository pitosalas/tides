#!/usr/bin/env python3
# noaa.py — NOAA CO-OPS API client with local JSON cache
# Author: Pito Salas and Claude Code
# Open Source Under MIT license

import json
import sys
import time
from pathlib import Path

import requests

HARCON_URL = "https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/{station_id}/harcon.json"
DATUMS_URL = "https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/{station_id}/datums.json"
PREDICTIONS_URL = (
    "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter"
    "?station={station_id}&product=predictions&datum=MLLW"
    "&units=english&time_zone=GMT&interval=h&format=json"
    "&begin_date={begin}&end_date={end}&application=tides_tool"
)
CACHE_MAX_AGE_DAYS = 30
DATA_DIR = Path(__file__).parent.parent.parent / "data"


def cache_path(station_id: str) -> Path:
    return DATA_DIR / f"{station_id}_harcon.json"


def cache_is_fresh(path: Path) -> bool:
    if not path.exists():
        return False
    age_seconds = time.time() - path.stat().st_mtime
    return age_seconds < CACHE_MAX_AGE_DAYS * 86400


def fetch_constituents(station_id: str) -> list[dict]:
    path = cache_path(station_id)
    if cache_is_fresh(path):
        print(f"cache hit: {path}", file=sys.stderr)
        return json.loads(path.read_text())["HarmonicConstituents"]
    print(f"cache miss: fetching from NOAA", file=sys.stderr)
    url = HARCON_URL.format(station_id=station_id)
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    data = response.json()
    DATA_DIR.mkdir(exist_ok=True)
    path.write_text(json.dumps(data))
    return data["HarmonicConstituents"]


def fetch_datum_offset(station_id: str) -> float:
    path = DATA_DIR / f"{station_id}_datums.json"
    if cache_is_fresh(path):
        print(f"cache hit: {path}", file=sys.stderr)
        data = json.loads(path.read_text())
    else:
        print(f"cache miss: fetching datums from NOAA", file=sys.stderr)
        url = DATUMS_URL.format(station_id=station_id)
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        DATA_DIR.mkdir(exist_ok=True)
        path.write_text(json.dumps(data))
    by_name = {d["name"]: float(d["value"]) for d in data["datums"]}
    return by_name["MSL"] - by_name["MLLW"]


def fetch_predictions(station_id: str, begin: str, end: str) -> list[dict]:
    url = PREDICTIONS_URL.format(station_id=station_id, begin=begin, end=end)
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    data = response.json()
    if "predictions" not in data:
        raise ValueError(f"NOAA API error: {data.get('error', data)}")
    return data["predictions"]
