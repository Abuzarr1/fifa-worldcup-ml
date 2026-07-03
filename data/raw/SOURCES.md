# Data Sources — Sprint 0 Checklist

Work through this list in order. Check each box as you attach/download the dataset.
Do this inside a **Kaggle Notebook** where possible — no download step needed, you just
"Add Data" and it's mounted at `/kaggle/input/...`.

## 1. Player ratings (for Player Evaluation track — Sprint 2)
- [ ] **Kaggle: "FIFA 22-24 Player Stats"** or similar EA Sports FC ratings dataset
      Search Kaggle for: `fifa players dataset`
      Gives: pace, shooting, passing, dribbling, defending, physical, position, age, club, nationality
      Note: latest public datasets go up to FIFA 23/24 ratings — fine as a *base* skill level,
      we'll layer in 2026 tournament form on top in Sprint 2.

## 2. Historical international match results (for Elo + team model — Sprint 1)
- [ ] **Kaggle: "International football results from 1872 to 2024"**
      (search: `international football results kaggle`)
      Gives: date, home_team, away_team, home_score, away_score, tournament, city, country, neutral

## 3. Elo ratings history (for Elo baseline — Sprint 1)
- [ ] **eloratings.net** — download or scrape current national team Elo ratings
      URL: https://www.eloratings.net/
      Note: no bulk CSV officially, but the 1872-2024 results dataset above is enough to
      *compute* your own Elo from scratch (recommended — gives you full control + it'll
      already be current through today's 2026 results once you add them).

## 4. 2026 World Cup specific data (for live predictions — Sprint 1/7)
- [ ] **Fixtures + results so far**: build/update this manually or scrape from
      https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026
      or ESPN's schedule page. Needs: date, team_home, team_away, score, stage
      (group/R32/R16/QF/SF/Final), venue, host_advantage flag
- [ ] **Squads**: final 2026 squads (26 players per team), for mapping player ratings
      to each team roster. FIFA.com publishes official squad lists.

## 5. Advanced stats (optional, improves accuracy — Sprint 2/3)
- [ ] **FBref** (fbref.com) — xG, xA, progressive passes per match, free to scrape/copy tables
- [ ] **StatsBomb Open Data** (github.com/statsbomb/open-data) — free event-level data,
      useful if you want deeper player impact metrics later

---

## Once downloaded, save cleaned versions here as:

```
data/processed/
├── matches_historical.csv       # from source #2, cleaned
├── elo_ratings_current.csv      # computed from source #2/#3, through today
├── player_ratings.csv           # from source #1, cleaned
├── wc2026_fixtures_results.csv  # from source #4, updated daily during tournament
└── wc2026_squads.csv            # from source #4
```

## Column naming convention (keep consistent across all files)

Use these exact column names so Sprint 3 merging doesn't turn into a nightmare:
- `team` (not `country` or `nation`) — standardize names (e.g. "USA" not "United States")
- `date` (ISO format: YYYY-MM-DD)
- `home_team`, `away_team`, `home_score`, `away_score`
- `stage` (values: `group`, `r32`, `r16`, `qf`, `sf`, `final`)
