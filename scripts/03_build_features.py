"""Build the master nominee-year dataset (one row per nominee per award year).

Individual stats come from Transfermarkt appearances inside each award's
eligibility window. Team outcomes (league title, UCL win/progress, international
trophy, team results in the player's games) are derived from match data, with
international winners hand-coded where the dataset lacks the final.
Output: data/processed/master.csv
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TM = ROOT / "data/raw/tm"

LEAGUES = ["GB1", "ES1", "IT1", "L1", "FR1", "NL1", "PO1"]
NT_COMPS = ["FIWC", "EURO", "COPA", "AFCN", "AFAC"]
CL_STAGE = [("Semi", 4), ("Quarter", 3), ("ast 16", 2), ("Group", 1), ("Final", 5),
            ("intermediate", 1)]

# Major international trophies won inside each award's window (TM citizenship names)
INTL_WINNERS = {
    2014: ["Germany"], 2015: ["Chile", "Cote d'Ivoire"], 2016: ["Portugal", "Chile"],
    2017: ["Cameroon"], 2018: ["France"], 2019: ["Brazil", "Algeria"],
    2021: ["Italy", "Argentina"], 2022: ["Senegal"], 2023: ["Argentina"],
    2024: ["Spain", "Argentina", "Cote d'Ivoire"],
}


def window(year):
    if year >= 2022:
        return pd.Timestamp(f"{year-1}-08-01"), pd.Timestamp(f"{year}-07-31")
    return pd.Timestamp(f"{year-1}-11-01"), pd.Timestamp(f"{year}-10-31")


def season_of(year):
    """League/UCL season (start year) whose finish falls in the award window."""
    return year - 1


nom = pd.read_csv(ROOT / "data/processed/ballondor_nominees.csv")
ids = pd.read_csv(ROOT / "data/processed/nominee_ids.csv")[["year", "player", "player_id"]]
nom = nom.merge(ids, on=["year", "player"])

players = pd.read_csv(TM / "players.csv.gz").set_index("player_id")
clubs = pd.read_csv(TM / "clubs.csv.gz").set_index("club_id")["name"]
games = pd.read_csv(TM / "games.csv.gz", parse_dates=["date"])
club_games = pd.read_csv(TM / "club_games.csv.gz")
apps = pd.read_csv(TM / "appearances.csv.gz", parse_dates=["date"])
apps = apps[apps.player_id.isin(nom.player_id)]
vals = pd.read_csv(TM / "player_valuations.csv.gz", parse_dates=["date"])
vals = vals[vals.player_id.isin(nom.player_id)]

# --- League champions: most points (3/1/0) per league-season, from match results
lg = club_games.merge(games[["game_id", "competition_id", "season"]], on="game_id")
lg = lg[lg.competition_id.isin(LEAGUES)]
lg["pts"] = np.select([lg.own_goals > lg.opponent_goals, lg.own_goals == lg.opponent_goals], [3, 1], 0)
lg["gd"] = lg.own_goals - lg.opponent_goals
table = lg.groupby(["competition_id", "season", "club_id"])[["pts", "gd"]].sum().reset_index()
champs = (table.sort_values(["pts", "gd"], ascending=False)
          .groupby(["competition_id", "season"]).head(1))
champ_set = set(zip(champs.season, champs.club_id))

# --- UCL: winner from the final's score (shootout goals are included in the data)
cl = games[games.competition_id == "CL"].copy()
finals = cl[cl["round"] == "Final"]
ucl_winner = {r.season: (r.home_club_id if r.home_club_goals > r.away_club_goals else r.away_club_id)
              for r in finals.itertuples()}


def stage(rnd):
    return next((v for k, v in CL_STAGE if k.lower() in str(rnd).lower()), 0)


cl["stage"] = cl["round"].map(stage)
cl_long = pd.concat([cl[["season", "home_club_id", "stage"]].rename(columns={"home_club_id": "club_id"}),
                     cl[["season", "away_club_id", "stage"]].rename(columns={"away_club_id": "club_id"})])
cl_progress = cl_long.groupby(["season", "club_id"]).stage.max()
for s, c in ucl_winner.items():
    cl_progress[(s, c)] = 6

# --- Team results in the player's own appearances
apps = apps.merge(games[["game_id", "season"]], on="game_id", how="left")
apps = apps.merge(club_games[["game_id", "club_id", "own_goals", "opponent_goals", "is_win"]],
                  left_on=["game_id", "player_club_id"], right_on=["game_id", "club_id"], how="left")

rows = []
for n in nom.itertuples():
    lo, hi = window(n.year)
    a = apps[(apps.player_id == n.player_id) & (apps.date >= lo) & (apps.date <= hi)]
    club_a = a[~a.competition_id.isin(NT_COMPS)]
    league_a = a[a.competition_id.isin(LEAGUES + ["A1", "SA1", "MLS1", "TR1", "RU1", "SC1", "BE1"])]
    cl_a = a[a.competition_id == "CL"]
    nt_a = a[a.competition_id.isin(NT_COMPS)]
    mins = a.minutes_played.sum()
    club_mins = club_a.groupby("player_club_id").minutes_played.sum().sort_values(ascending=False)
    main_club = club_mins.index[0] if len(club_mins) else np.nan
    s = season_of(n.year)
    # trophies only count for the club(s) the player was at in the deciding season
    cl_s = cl_a[cl_a.season == s]
    league_s = club_a[club_a.competition_id.isin(LEAGUES) & (club_a.season == s)]
    p = players.loc[n.player_id]
    v = vals[(vals.player_id == n.player_id) & (vals.date <= hi)].sort_values("date")
    # clubs with >= 900 minutes in the window: used for the networks
    net_clubs = club_mins[club_mins >= 900].index.tolist() or [main_club]
    citizenship = str(p.country_of_citizenship)
    rows.append({
        "year": n.year, "player": n.player, "player_id": n.player_id,
        "position": p.position, "sub_position": p.sub_position, "nationality": citizenship,
        "age": (hi - pd.Timestamp(p.date_of_birth)).days / 365.25 if pd.notna(p.date_of_birth) else np.nan,
        "main_club_id": main_club, "main_club": clubs.get(main_club, str(main_club)),
        "net_club_ids": "|".join(str(int(c)) for c in net_clubs if pd.notna(c)),
        "minutes": mins, "apps": len(a),
        "goals": a.goals.sum(), "assists": a.assists.sum(),
        "g90": a.goals.sum() / mins * 90 if mins else 0,
        "a90": a.assists.sum() / mins * 90 if mins else 0,
        "league_goals": league_a.goals.sum(), "league_assists": league_a.assists.sum(),
        "cl_minutes": cl_a.minutes_played.sum(), "cl_ga": cl_a.goals.sum() + cl_a.assists.sum(),
        "nt_minutes": nt_a.minutes_played.sum(), "nt_ga": nt_a.goals.sum() + nt_a.assists.sum(),
        "cards": a.yellow_cards.sum() + 3 * a.red_cards.sum(),
        "team_win_rate": club_a.is_win.mean(),
        "team_gd90": ((club_a.own_goals - club_a.opponent_goals).sum() / club_a.minutes_played.sum() * 90)
        if club_a.minutes_played.sum() else np.nan,
        "market_value_m": v.market_value_in_eur.iloc[-1] / 1e6 if len(v) else np.nan,
        "league_title": int(any((s, c) in champ_set and m >= 900
                                for c, m in league_s.groupby("player_club_id").minutes_played.sum().items())),
        "ucl_win": int(ucl_winner.get(s) in set(cl_s.player_club_id)),
        "ucl_stage": max([cl_progress.get((s, c), 0) for c in set(cl_s.player_club_id)] or [0]),
        "intl_trophy": int(any(w.lower() in citizenship.lower().replace("ô", "o")
                               for w in INTL_WINNERS.get(n.year, []))),
        "vote_share": n.vote_share, "rank": n.rank, "winner": n.winner,
        "wiki_position": n.position,
    })

master = pd.DataFrame(rows)
# Network-derived: nominees sharing the same main club in the same year
master["nominated_teammates"] = master.groupby(["year", "main_club_id"]).player.transform("size") - 1
master["post2022"] = (master.year >= 2022).astype(int)
master.to_csv(ROOT / "data/processed/master.csv", index=False)

print(master.describe().T[["count", "mean", "min", "max"]].round(2).to_string())
print("\nChampions check (top-5, by season):")
names = champs.assign(club=champs.club_id.map(clubs))
print(names[names.competition_id.isin(LEAGUES[:5])].pivot(index="season", columns="competition_id", values="club")
      .loc[2012:2024].to_string())
print("\nUCL winners:", {s: clubs.get(c) for s, c in sorted(ucl_winner.items())})
