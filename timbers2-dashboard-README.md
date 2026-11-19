# Timbers2 Recruiting and Player Development Dashboard

**Status:** In progress

An independent project that uses public MLS NEXT Pro data to answer two questions:

1. Which MLS NEXT Pro players could fill open roster spots for Timbers2 (T2)?
2. Which current T2 players are improving across seasons?

> This project is not affiliated with or endorsed by the Portland Timbers or Timbers2. It uses only publicly available data.

## Planned approach

```text
American Soccer Analysis API → Python (pull + validate) → PostgreSQL → SQL metrics → Tableau dashboard
```

- [ ] Pull MLS NEXT Pro player data from the American Soccer Analysis API
- [ ] Validate the data (missing values, duplicates, impossible numbers)
- [ ] Load it into a PostgreSQL database that keeps each season's history
- [ ] Define statistical profiles for each position and explain the choices
- [ ] Calculate per-90 rates and position percentiles with a minimum-minutes cutoff
- [ ] Build a Tableau dashboard with three views: player finder, player comparison, and T2 development tracker
- [ ] Write a one-page scouting note on one player

## Tools

Python, PostgreSQL, SQL, Tableau

## Data source

Player and team data from [American Soccer Analysis](https://www.americansocceranalysis.com/).

## Known limits

- Public data cannot measure off-ball work, physical output, or tactical fit.
- Players with few minutes produce unreliable rates, so results use a minimum-minutes cutoff.
- Rankings identify players worth watching on film, not players to sign.
