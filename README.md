# Period Tracker

I'm replacing my period tracking app with this personal data science project to record my cycles, track daily mood and energy, and forecast my next period using my own historical data.

Last updated: Dec 23, 2026

<table>
  <tr>
    <td width="50%" valign="top"><img src="calendar/current_month.svg" alt="December 2026 recorded cycle" width="100%"></td>
    <td width="50%" valign="top"><img src="calendar/next_month.svg" alt="January 2027 predicted cycle" width="100%"></td>
  </tr>
</table>

### January 2027 · Outlook

- **Period:** Jan 22–26 (estimated)
- **Possible start window:** Jan 19–27
- **PMS:** Around Jan 17 (five-day assumption)
- 😴 **Jan 22:** Possibly tired
- ⚡ **Jan 23:** Possibly energetic

### Prediction notes

- Period forecast: last 12 usable cycle intervals.
- Pink window: possible start dates, not bleeding duration.
- Mood forecast: very low confidence; one observation per cycle day, conditional on predicted period start.
- Other moods: unknown.
- Estimates only; not contraception guidance.

[Daily mood history](data/mood_history.csv) · [Five-year analysis](analysis/README.md) · [Prediction methodology](analysis/TECHNICAL.md)
