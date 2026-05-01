# Spec — tides

## Purpose

Command-line Python tool that fetches harmonic tidal constituents from NOAA CO-OPS API and generates a predicted tide graph for any NOAA tide station. Output should visually match the official NOAA water levels graph.

## Background

Tidal height at any moment is modeled as a sum of sinusoidal components:

```
h(t) = Z0 + Σ [ Aᵢ * cos( ωᵢ * t - φᵢ ) ]
```

Where:
- `Z0` = mean sea level offset (datum correction)
- `Aᵢ` = amplitude in feet
- `ωᵢ` = angular speed in degrees/hour (constant per constituent name)
- `φᵢ` = phase in degrees GMT (from NOAA API)
- `t`  = hours since a reference epoch (UTC)

NOAA publishes the 37 harmonic constituents for each station. Boston (8443970) is dominated by M2 (amplitude 4.5 ft), making it a classic semidiurnal port with ~2 high tides and ~2 low tides per day.

## Target station (initial)

- Station: Boston, MA
- ID: 8443970
- Datum: MLLW
- Units: feet
- Timezone: UTC for computation, display in local time (EST/EDT)

## Data sources

- Harmonic constituents API: `https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/{id}/harcon.json`
- Official predictions (for validation): `https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?station={id}&product=predictions&datum=MLLW&units=english&time_zone=GMT&interval=h&format=json&begin_date=YYYYMMDD&end_date=YYYYMMDD`
- Datum offsets API: `https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi/stations/{id}/datums.json`

## Output

- PNG graph: x-axis = date/time, y-axis = water level (feet, MLLW)
- Time range: configurable, default = current month
- Two series: our harmonic prediction vs NOAA official prediction (for validation)
- High/low tide markers optional

## Acceptance criterion

Our computed tide curve should be visually indistinguishable from NOAA's official predicted tide line (within ~0.1 ft RMS error).

## Constituent angular speeds (degrees/hour)

Standard values used for named constituents:

| Constituent | Speed (°/hr) |
|-------------|-------------|
| M2 | 28.9841042 |
| S2 | 30.0000000 |
| N2 | 28.4397295 |
| K2 | 30.0821373 |
| K1 | 15.0410686 |
| O1 | 13.9430356 |
| P1 | 14.9589314 |
| Q1 | 13.3986609 |
| 2Q1 | 12.8542862 |
| RHO | 13.4715145 |
| J1 | 15.5854433 |
| OO1 | 16.1391017 |
| M1 | 14.4920521 |
| S1 | 15.0000000 |
| M4 | 57.9682084 |
| MS4 | 58.9841042 |
| MN4 | 57.4238337 |
| S4 | 60.0000000 |
| M6 | 86.9523126 |
| S6 | 90.0000000 |
| M8 | 115.9364169 |
| MK3 | 44.0251729 |
| 2MK3 | 42.9271398 |
| M3 | 43.4761563 |
| MF | 1.0980331 |
| MM | 0.5443747 |
| SSA | 0.0821373 |
| SA | 0.0410686 |
| MSF | 1.0158958 |
| NU2 | 28.5125831 |
| MU2 | 27.9682084 |
| 2N2 | 27.8953548 |
| LAM2 | 29.4556253 |
| L2 | 29.5284789 |
| T2 | 29.9589314 |
| R2 | 30.0410686 |
| 2SM2 | 31.0158958 |
