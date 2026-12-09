"""Match Ballon d'Or nominees to Transfermarkt player_ids.

Strategy: normalize names (strip accents, lowercase), match on full name, then
on last name / single-name, keeping the candidate with the most minutes in the
award's eligibility window. Manual overrides cover known mismatches.
Output: data/processed/nominee_ids.csv
"""
import unicodedata
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
TM = ROOT / "data/raw/tm"


def norm(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode()
    return " ".join(s.lower().replace("-", " ").replace(".", "").replace("'", "").split())


def window(year):
    """Eligibility window: calendar-ish before 2022, season-based from 2022."""
    if year >= 2022:
        return pd.Timestamp(f"{year-1}-08-01"), pd.Timestamp(f"{year}-07-31")
    return pd.Timestamp(f"{year-1}-11-01"), pd.Timestamp(f"{year}-10-31")


# Wikipedia name -> Transfermarkt name, where normalization isn't enough
OVERRIDES = {
    "vinicius junior": "vinicius junior",
    "neymar": "neymar",
    "son heung min": "heung min son",
    "kim min jae": "min jae kim",
    "cesar azpilicueta": "cesar azpilicueta",
    "alisson": "alisson",
    "rodri": "rodri",
}

# (year, Wikipedia name) -> player_id, for wrong same-name picks found by club check
ID_FIX = {(2018, "Marcelo"): 44501}

nominees = pd.read_csv(ROOT / "data/processed/ballondor_nominees.csv")
players = pd.read_csv(TM / "players.csv.gz")
players["key"] = players["name"].map(norm)
players["last"] = players["last_name"].fillna(players["name"]).map(norm)

apps = pd.read_csv(TM / "appearances.csv.gz", parse_dates=["date"],
                   usecols=["player_id", "date", "minutes_played"])

rows = []
for _, n in nominees.iterrows():
    key = OVERRIDES.get(norm(n.player), norm(n.player))
    lo, hi = window(n.year)
    mins = apps[(apps.date >= lo) & (apps.date <= hi)].groupby("player_id").minutes_played.sum()
    cands = players[players.key == key]
    how = "full"
    if cands.empty:
        cands = players[players["last"] == key.split()[-1]]
        how = "last"
    cands = cands.assign(win_minutes=cands.player_id.map(mins).fillna(0))
    cands = cands[cands.win_minutes > 0].sort_values("win_minutes", ascending=False)
    if cands.empty:
        rows.append({"year": n.year, "player": n.player, "player_id": None, "how": "UNMATCHED"})
        continue
    fix = ID_FIX.get((n.year, n.player))
    best = cands[cands.player_id == fix].iloc[0] if fix else cands.iloc[0]
    rows.append({"year": n.year, "player": n.player, "player_id": int(best.player_id),
                 "tm_name": best["name"], "how": how, "n_cands": len(cands),
                 "win_minutes": best.win_minutes})

out = pd.DataFrame(rows)
out.to_csv(ROOT / "data/processed/nominee_ids.csv", index=False)
print(out.how.value_counts())
print(out[(out.how != "full") | (out.n_cands > 1)].to_string())
