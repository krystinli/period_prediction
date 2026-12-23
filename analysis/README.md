# Five-year cycle analysis

**2022–2026 · through December 22, 2026**

| Recorded starts | Usable intervals | Average cycle | Typical period |
|---:|---:|---:|---:|
| 51 | 49 | 32.3 days | 5 days |

## 1. Cycle length

![Annual cycle averages](cycle_trend.svg)

Average cycle length declined from 33.0 days in 2023 to 31.3 days in 2026. The 2022 estimate is less reliable because it uses only three intervals.

| Year | Usable intervals | Mean days | Median days | Range | SD (days) |
|---|---:|---:|---:|---|---:|
| 2022 | 3 | 35.7 | 36 | 32–39 | 2.9 |
| 2023 | 11 | 33.0 | 33 | 24–44 | 4.7 |
| 2024 | 12 | 32.4 | 32.5 | 28–38 | 3.1 |
| 2025 | 11 | 31.7 | 31 | 27–41 | 3.7 |
| 2026 | 12 | 31.3 | 30 | 28–36 | 3.0 |

![Cycle interval history](cycle_history.svg)

2026 was more consistent than 2023 (population SD fell about 37%). This is descriptive, not a statistically established or medical trend. The latest interval was 36 days.

## 2. Period duration

![Period duration distribution](period_duration.svg)

Mean: **5.2 days**; median: **5 days**. 74% lasted exactly five days, and 94% lasted four to six days. December 2026 is ongoing or has no recorded end, so it is excluded from duration statistics.

## 3. PMS

Only December 2026 has dated PMS observations: December 10 and 21, respectively 12 and 1 days before the December 22 period. These are separate symptom days, not a continuous range. PMS observations now live in [daily mood history](../data/mood_history.csv). Unlogged days and blank mood fields mean unknown, not no symptoms. More records are needed to estimate a PMS pattern.

## 4. Method and limitations

- Source: [canonical CSV](../data/period_history.csv), snapshot blob `45764a9df274331bbff1261e54d25b2558e89e42`.
- Five calendar years (2022–2026), not a rolling 60-month window. No pre-2022 interval is carried into the analysis.
- Cycle length is elapsed days between observed starts. Intervals 21–45 days are retained as an analytical heuristic, not a medical normality rule. One 65-day interval ending October 28, 2022 is excluded as ambiguous. The pregnancy/childbirth gap is not treated as a cycle; other gaps may be missing data or delayed starts, not confirmed missed periods.
- Period duration is inclusive of start and end. SD uses the population formula. No missing values are imputed.
- Annual intervals are assigned to the year of their ending start date. Estimates are descriptive, not medical advice.

[Technical prediction methodology](TECHNICAL.md) · [Python script](analysis.py)
