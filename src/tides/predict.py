#!/usr/bin/env python3
# predict.py — harmonic tide prediction engine
# Author: Pito Salas and Claude Code
# Open Source Under MIT license

import math
from datetime import datetime, timedelta, timezone

import tides.astro as astro_mod
import tides.speeds as speeds_mod


def compute_height(constituents: list[dict], z0: float, t_hours: float,
                   v0_map: dict[str, float], nodal_map: dict[str, tuple[float, float]]) -> float:
    total = z0
    for c in constituents:
        amp = float(c["amplitude"])
        if amp == 0.0:
            continue
        name = c["name"]
        if name not in speeds_mod.SPEEDS:
            continue
        G = float(c["phase_GMT"])
        omega = speeds_mod.SPEEDS[name]
        V0 = v0_map.get(name, 0.0)
        f, u = nodal_map.get(name, (1.0, 0.0))
        angle = V0 + omega * t_hours + u - G
        total += f * amp * math.cos(math.radians(angle))
    return total


def hourly_series(constituents: list[dict], z0: float,
                  start_utc: datetime, end_utc: datetime) -> list[tuple[datetime, float]]:
    angles = astro_mod.astro_angles(start_utc)
    N_deg = angles["N"]
    v0_map = {c["name"]: astro_mod.equilibrium_arg(c["name"], angles)
              for c in constituents}
    nodal_map = {c["name"]: astro_mod.nodal_corrections(c["name"], N_deg)
                 for c in constituents}
    result = []
    current = start_utc.replace(minute=0, second=0, microsecond=0)
    while current <= end_utc:
        t = (current - start_utc).total_seconds() / 3600.0
        height = compute_height(constituents, z0, t, v0_map, nodal_map)
        result.append((current, height))
        current += timedelta(hours=1)
    return result
