#!/usr/bin/env python3
# astro.py — astronomical arguments, Doodson numbers, nodal corrections
# Author: Pito Salas and Claude Code
# Open Source Under MIT license

import math
from datetime import datetime

JD_J1900 = 2415020.5  # midnight Jan 1, 1900 UTC (Schureman "Jan 0.0, 1900")

# Doodson numbers [n_T, n_s, n_h, n_p, n_N, n_p1]
# T = mean solar hour angle (180° at midnight UTC)
DOODSON: dict[str, list[int]] = {
    "M2":   [ 2, -2,  2,  0,  0,  0],
    "S2":   [ 2,  0,  0,  0,  0,  0],
    "N2":   [ 2, -3,  2,  1,  0,  0],
    "K2":   [ 2,  0,  2,  0,  0,  0],
    "K1":   [ 1,  0,  1,  0,  0,  0],
    "O1":   [ 1, -2,  1,  0,  0,  0],
    "P1":   [ 1,  0, -1,  0,  0,  0],
    "Q1":   [ 1, -3,  1,  1,  0,  0],
    "2Q1":  [ 1, -4,  1,  2,  0,  0],
    "RHO":  [ 1, -3,  3, -1,  0,  0],
    "J1":   [ 1,  1,  1, -1,  0,  0],
    "OO1":  [ 1,  2,  1,  0,  0,  0],
    "M1":   [ 1, -1,  1,  0,  0,  0],
    "S1":   [ 1,  0,  0,  0,  0,  0],
    "M4":   [ 4, -4,  4,  0,  0,  0],
    "MS4":  [ 4, -2,  2,  0,  0,  0],
    "MN4":  [ 4, -5,  4,  1,  0,  0],
    "S4":   [ 4,  0,  0,  0,  0,  0],
    "M6":   [ 6, -6,  6,  0,  0,  0],
    "S6":   [ 6,  0,  0,  0,  0,  0],
    "M8":   [ 8, -8,  8,  0,  0,  0],
    "MK3":  [ 3, -2,  3,  0,  0,  0],
    "2MK3": [ 3, -4,  3,  0,  0,  0],
    "M3":   [ 3, -3,  3,  0,  0,  0],
    "MF":   [ 0,  2,  0,  0,  0,  0],
    "MM":   [ 0,  1,  0, -1,  0,  0],
    "SSA":  [ 0,  0,  2,  0,  0,  0],
    "SA":   [ 0,  0,  1,  0,  0,  0],
    "MSF":  [ 0,  2, -2,  0,  0,  0],
    "NU2":  [ 2, -3,  4, -1,  0,  0],
    "MU2":  [ 2, -4,  4,  0,  0,  0],
    "2N2":  [ 2, -4,  2,  2,  0,  0],
    "LAM2": [ 2, -1,  0,  1,  0,  0],
    "L2":   [ 2, -1,  2, -1,  0,  0],
    "T2":   [ 2,  0, -1,  0,  0,  1],
    "R2":   [ 2,  0,  1,  0,  0, -1],
    "2SM2": [ 2,  2, -2,  0,  0,  0],
}


def julian_day(dt: datetime) -> float:
    y, m, d = dt.year, dt.month, dt.day
    frac = (dt.hour + dt.minute / 60.0 + dt.second / 3600.0) / 24.0
    if m <= 2:
        y -= 1
        m += 12
    A = int(y / 100)
    B = 2 - A + int(A / 4)
    return int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + d + B - 1524.5 + frac


def astro_angles(dt: datetime) -> dict[str, float]:
    D = julian_day(dt) - JD_J1900
    utc_h = dt.hour + dt.minute / 60.0 + dt.second / 3600.0
    return {
        "T":  (15.0 * utc_h + 180.0) % 360.0,
        "s":  (277.0248 + 13.17639647 * D) % 360.0,
        "h":  (280.1895 +  0.98564734 * D) % 360.0,
        "p":  (334.3853 +  0.11140408 * D) % 360.0,
        "N":  (259.1568 -  0.05295392 * D) % 360.0,
        "p1": (281.2209 +  0.00004706 * D) % 360.0,
    }


def equilibrium_arg(name: str, angles: dict[str, float]) -> float:
    nums = DOODSON.get(name)
    if nums is None:
        return 0.0
    nT, ns, nh, np_, nN, np1 = nums
    V = (nT * angles["T"] + ns * angles["s"] + nh * angles["h"] +
         np_ * angles["p"] + nN * angles["N"] + np1 * angles["p1"])
    return V % 360.0


def _m2_fu(cN: float, sN: float) -> tuple[float, float]:
    x, y = 1.0 - 0.03731 * cN, 0.03731 * sN
    return math.sqrt(x*x + y*y), math.degrees(math.atan2(y, x))


def nodal_corrections(name: str, N_deg: float) -> tuple[float, float]:
    """Return (f, u_degrees) nodal factor and angle correction."""
    cN = math.cos(math.radians(N_deg))
    sN = math.sin(math.radians(N_deg))
    c2N = math.cos(math.radians(2 * N_deg))
    s2N = math.sin(math.radians(2 * N_deg))

    if name in ("M2", "N2", "2N2", "NU2", "MU2", "LAM2", "L2"):
        return _m2_fu(cN, sN)

    if name == "K1":
        x = 1.0 + 0.1158 * cN - 0.0029 * c2N
        y = 0.1554 * sN - 0.0029 * s2N
        return math.sqrt(x*x + y*y), math.degrees(math.atan2(y, x))

    if name == "K2":
        x = 1.0 + 0.2852 * cN + 0.0324 * c2N
        y = 0.3108 * sN + 0.0324 * s2N
        return math.sqrt(x*x + y*y), math.degrees(math.atan2(y, x))

    if name in ("O1", "Q1", "2Q1", "RHO"):
        x = 1.0 - 0.1889 * cN + 0.0058 * c2N
        y = 0.1554 * sN - 0.0058 * s2N
        return math.sqrt(x*x + y*y), math.degrees(math.atan2(y, x))

    if name == "M4":
        f, u = _m2_fu(cN, sN)
        return f * f, 2 * u

    if name == "MN4":
        f, u = _m2_fu(cN, sN)
        return f * f, 2 * u

    if name == "M6":
        f, u = _m2_fu(cN, sN)
        return f ** 3, 3 * u

    if name == "M8":
        f, u = _m2_fu(cN, sN)
        return f ** 4, 4 * u

    if name == "MK3":
        fm, um = _m2_fu(cN, sN)
        xk = 1.0 + 0.1158 * cN - 0.0029 * c2N
        yk = 0.1554 * sN - 0.0029 * s2N
        fk = math.sqrt(xk*xk + yk*yk)
        uk = math.degrees(math.atan2(yk, xk))
        return fm * fk, um + uk

    if name == "2MK3":
        fm, um = _m2_fu(cN, sN)
        xk = 1.0 + 0.1158 * cN - 0.0029 * c2N
        yk = 0.1554 * sN - 0.0029 * s2N
        fk = math.sqrt(xk*xk + yk*yk)
        uk = math.degrees(math.atan2(yk, xk))
        return fm * fm / fk, 2 * um - uk

    if name == "MS4":
        return _m2_fu(cN, sN)

    if name == "MF":
        x = 1.0 + 0.1578 * cN + 0.0038 * c2N
        y = 0.1567 * sN + 0.0038 * s2N
        return math.sqrt(x*x + y*y), math.degrees(math.atan2(y, x))

    if name == "MM":
        return 1.0 - 0.1302 * cN + 0.0047 * c2N, 0.0

    if name == "J1":
        x = 1.0 + 0.1688 * cN
        y = -0.1688 * sN
        return math.sqrt(x*x + y*y), math.degrees(math.atan2(y, x))

    if name == "OO1":
        x = 1.0 + 0.6398 * cN + 0.1098 * c2N
        y = -0.6398 * sN - 0.1098 * s2N
        return math.sqrt(x*x + y*y), math.degrees(math.atan2(y, x))

    return 1.0, 0.0
