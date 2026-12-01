# Hypotheses, written before the weather data was downloaded (1 Dec 2026)

**Company:** Air Astana. **Process step studied:** take-off of Airbus neo aircraft from Almaty (UAAA) in freezing fog.

**Public fact that defines the target:** Air Astana says Airbus limits neo departures when there is freezing (supercooled) fog and visibility is below 150 m.

**Target column `restricted` = 1** when a METAR report shows fog (FG), air temperature below 0 °C and visibility below 150 m. Otherwise 0.
METAR gives visibility, not runway visual range (RVR), so this is a proxy for the real limit.

**Period:** 1 November to the end of February, five winters, 2021/22 to 2025/26. **Stations:** Almaty UAAA, Astana UACC.
**Local time:** legal local time of the date (UTC+6 before 1 March 2024, UTC+5 after).

## Pair 1: when does it get stuck? (Almaty only)
- **H0:** the share of restricted reports is the same at night/morning (22:00-09:59) and in the daytime (10:00-21:59).
- **H1:** the shares are different.
- Test: chi-square, 2x2, alpha 0.05.

## Pair 2: where does it get stuck? (all hours)
- **H0:** the share of restricted reports is the same at Almaty and Astana.
- **H1:** the shares are different.
- Test: chi-square, 2x2, alpha 0.05.

## Check fixed in advance
Fog lasts for hours, so neighbouring reports are not independent and chi-square will look too sure.
Both pairs are therefore repeated with one value per calendar day (share of restricted reports), using a paired t-test between
night/morning and daytime of the same date (pair 1) and between airports on the same date (pair 2).
If chi-square and the daily test disagree, the daily test decides.

Sensitivity only, not used to choose a result: visibility below 550 m instead of 150 m.
