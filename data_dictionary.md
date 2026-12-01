# Data dictionary: data_clean.csv (57,420 rows, 18 columns)
Missing-value code: empty cell. One row = one routine METAR report.

| Column | Meaning | Type | Unit | Allowed range |
|---|---|---|---|---|
| station | UAAA = Almaty, UACC = Astana | category | – | 2 values |
| datetime_utc | Report time | datetime | UTC | 31 Oct 2021 – 28 Feb 2026 |
| datetime_local | Legal local time (UTC+6 before 1 Mar 2024, then UTC+5) | datetime | – | Nov–Feb only |
| date_local | Local date | date | – | Nov–Feb |
| winter | Winter season | category | – | 2021/22 … 2025/26 |
| hour_local | Local hour | integer | h | 0–23 |
| period | night_morning = 22:00–09:59, day = 10:00–21:59 | category | – | 2 values |
| temp_c | Air temperature | numeric | °C | -50…40 |
| dewpoint_c | Dew point | numeric | °C | ≤ temp_c + 1 |
| rel_hum_pct | Relative humidity (from the archive) | numeric | % | 0–100 |
| wind_dir_deg | Wind direction (empty when variable) | numeric | degrees | 0–360 |
| wind_ms | Wind speed | numeric | m/s | 0–60 |
| pressure_hpa | Sea-level pressure (QNH) | numeric | hPa | 950–1080 |
| visibility_m | Prevailing visibility (9999 = 10 km or more) | numeric | m | 0–9999 |
| rvr_min_m | Lowest runway visual range in the report (empty when not reported) | numeric | m | 50–2000 |
| fog | 1 = fog reported at the airport (FG, FZFG, BCFG, PRFG, MIFG) | 0/1 | – | 0, 1 |
| **restricted** | **Target:** fog = 1, temp_c < 0, visibility_m < 150 | 0/1 | – | 0, 1 |
| restricted_550 | Same with visibility_m < 550 (sensitivity) | 0/1 | – | 0, 1 |

Missing values kept empty: wind_dir_deg 6,262; rvr_min_m 45,976; wind_ms 5; pressure_hpa 2. They are not used in the main tests, so no filling was needed. 9 rows without visibility or temperature were removed because the target cannot be computed.
