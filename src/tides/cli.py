#!/usr/bin/env python3
# cli.py — Click entry point for tides command
# Author: Pito Salas and Claude Code
# Open Source Under MIT license

from datetime import datetime, timezone

import click
from tabulate import tabulate

import tides.noaa as noaa
import tides.predict as predict_mod
import tides.validate as validate_mod


@click.group()
def cli():
    pass


@cli.command()
@click.option("--station", required=True, help="NOAA station ID (e.g. 8443970)")
def fetch(station):
    """Fetch and display harmonic constituents for a station."""
    constituents = noaa.fetch_constituents(station)
    rows = [
        [c["name"], c["amplitude"], c["phase_GMT"]]
        for c in constituents
    ]
    rows.sort(key=lambda r: float(r[1]), reverse=True)
    print(tabulate(rows, headers=["Name", "Amplitude (ft)", "Phase GMT (°)"]))


@cli.command()
@click.option("--station", required=True, help="NOAA station ID")
@click.option("--start", required=True, help="Start date YYYY-MM-DD")
@click.option("--end", required=True, help="End date YYYY-MM-DD")
def predict(station, start, end):
    """Print hourly tide predictions as CSV."""
    constituents = noaa.fetch_constituents(station)
    z0 = noaa.fetch_datum_offset(station)
    start_dt = datetime.strptime(start, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    end_dt = datetime.strptime(end, "%Y-%m-%d").replace(hour=23, tzinfo=timezone.utc)
    series = predict_mod.hourly_series(constituents, z0, start_dt, end_dt)
    print("datetime_utc,predicted_ft")
    for dt, height in series:
        print(f"{dt.strftime('%Y-%m-%dT%H:%M:%SZ')},{height:.3f}")


@cli.command()
@click.option("--station", required=True, help="NOAA station ID")
@click.option("--start", required=True, help="Start date YYYY-MM-DD")
@click.option("--end", required=True, help="End date YYYY-MM-DD")
def validate(station, start, end):
    """Compare our prediction against NOAA official predictions."""
    constituents = noaa.fetch_constituents(station)
    z0 = noaa.fetch_datum_offset(station)
    start_dt = datetime.strptime(start, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    end_dt = datetime.strptime(end, "%Y-%m-%d").replace(hour=23, tzinfo=timezone.utc)
    series = predict_mod.hourly_series(constituents, z0, start_dt, end_dt)
    begin_str = start_dt.strftime("%Y%m%d")
    end_str = end_dt.strftime("%Y%m%d")
    noaa_preds = noaa.fetch_predictions(station, begin_str, end_str)
    result = validate_mod.compare(series, noaa_preds)
    status = "PASS" if result["passed"] else "FAIL"
    rows = [
        ["RMS error (ft)", f"{result['rms']:.4f}"],
        ["Max error (ft)", f"{result['max_error']:.4f}"],
        ["Points compared", result["n_points"]],
        ["Result", status],
    ]
    print(tabulate(rows, tablefmt="simple"))
