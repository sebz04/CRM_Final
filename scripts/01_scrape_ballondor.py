"""Parse men's Ballon d'Or nominee tables (2013-2025) from saved Wikipedia pages.

Output: data/processed/ballondor_nominees.csv, one row per nominee-year with
rank, player, clubs (all clubs listed, '|'-separated), position (2022+ only),
raw points/percent and within-year vote share.
"""
import re
from pathlib import Path

import pandas as pd
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
YEARS = [2013, 2014, 2015, 2016, 2017, 2018, 2019, 2021, 2022, 2023, 2024, 2025]


def expand_table(table):
    """Return a grid of <td>/<th> cells with rowspan/colspan expanded."""
    grid, pending = [], {}
    for tr in table.find_all("tr"):
        row, col = [], 0
        cells = tr.find_all(["td", "th"], recursive=False)
        it = iter(cells)
        while True:
            if col in pending:
                cell, left = pending[col]
                row.append(cell)
                pending[col] = (cell, left - 1) if left > 1 else None
                if pending[col] is None:
                    del pending[col]
                col += 1
                continue
            cell = next(it, None)
            if cell is None:
                break
            span = int(cell.get("colspan", 1))
            rspan = int(cell.get("rowspan", 1))
            for _ in range(span):
                row.append(cell)
                if rspan > 1:
                    pending[col] = (cell, rspan - 1)
                col += 1
        while col in pending:  # trailing rowspans
            cell, left = pending.pop(col)
            row.append(cell)
            if left > 1:
                pending[col] = (cell, left - 1)
            col += 1
        grid.append(row)
    return grid


def text(cell):
    for sup in cell.find_all("sup"):
        sup.decompose()
    return cell.get_text(" ", strip=True)


def club_names(cell):
    links = [a.get_text(strip=True) for a in cell.find_all("a") if not a.find_parent("sup")]
    links = [l for l in links if l and not l.startswith("[")]
    return links or [text(cell)]


def nominee_tables(soup):
    """Men's nominee tables: header has Rank + Player + Club and Points/Percent."""
    out = []
    for table in soup.find_all("table", class_="wikitable"):
        header = [text(c).lower() for c in table.find("tr").find_all(["th", "td"])]
        if (header and header[0] == "rank" and "player" in header
                and any(h.startswith("club") for h in header)
                and any(h in ("points", "percent") for h in header)):
            out.append((table, header))
    return out


rows = []
for year in YEARS:
    soup = BeautifulSoup((ROOT / f"data/raw/wiki/{year}.html").read_text(), "lxml")
    tables = nominee_tables(soup)
    # 2013-15: top-3 table + ranks 4-23 table. Later years: first table is men's.
    tables = tables[:2] if year <= 2015 else tables[:1]
    for table, header in tables:
        idx = {h: i for i, h in enumerate(header)}
        club_col = next(i for h, i in idx.items() if h.startswith("club"))
        score_col = idx.get("points", idx.get("percent"))
        for row in expand_table(table)[1:]:
            if len(row) <= max(club_col, score_col):
                continue
            player = text(row[idx["player"]])
            score = text(row[score_col]).replace("%", "").replace(",", "")
            if not player or not re.match(r"^[\d.]+$", score):
                continue
            rows.append({
                "year": year,
                "rank": int(re.sub(r"\D", "", text(row[0])) or 0),
                "player": player,
                "clubs": "|".join(club_names(row[club_col])),
                "position": text(row[idx["position"]]) if "position" in idx else None,
                "nationality": text(row[idx.get("nationality", idx.get("national team"))])
                if ("nationality" in idx or "national team" in idx) else None,
                "score": float(score),
                "score_type": "percent" if "percent" in idx and score_col == idx["percent"] else "points",
            })

df = pd.DataFrame(rows).drop_duplicates(["year", "player"])
df["vote_share"] = df["score"] / df.groupby("year")["score"].transform("sum")
df["winner"] = df["rank"] == 1
out = ROOT / "data/processed/ballondor_nominees.csv"
df.to_csv(out, index=False)
print(df.groupby("year").agg(n=("player", "size"), share=("vote_share", "sum"),
                             winner=("player", lambda s: s.iloc[0])))
print("multi-club rows:\n", df[df.clubs.str.contains(r"\|")][["year", "player", "clubs"]])
