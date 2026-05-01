#!/usr/bin/env python3
# validate.py — compare our harmonic prediction against NOAA official predictions
# Author: Pito Salas and Claude Code
# Open Source Under MIT license

import math
from datetime import datetime, timezone


def parse_noaa_dt(t_str: str) -> datetime:
    return datetime.strptime(t_str, "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)


def compare(ours: list[tuple[datetime, float]], noaa_preds: list[dict]) -> dict:
    noaa_by_dt = {parse_noaa_dt(p["t"]): float(p["v"]) for p in noaa_preds}
    errors = []
    for dt, our_val in ours:
        noaa_val = noaa_by_dt.get(dt)
        if noaa_val is None:
            continue
        errors.append(our_val - noaa_val)
    if not errors:
        raise ValueError("No overlapping timestamps between our series and NOAA predictions")
    rms = math.sqrt(sum(e * e for e in errors) / len(errors))
    max_error = max(abs(e) for e in errors)
    return {
        "rms": rms,
        "max_error": max_error,
        "n_points": len(errors),
        "passed": rms < 0.1,
    }
