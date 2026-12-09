"""Bundle nominee, club and career-move data into the interactive network page.

Reads outputs/interactive/template.html, replaces the __DATA__ placeholder with
compact JSON and writes outputs/interactive/ballon_dor_network.html.
"""
import json
from pathlib import Path

import pandas as pd

from clubnames import short

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs/interactive"

m = pd.read_csv(ROOT / "data/processed/master_with_pca.csv")
moves = pd.read_csv(ROOT / "outputs/tables/nominee_moves.csv")
bridges = pd.read_csv(ROOT / "outputs/tables/career_move_network_clubs.csv", index_col=0)

nominees = [{
    "y": int(r.year), "p": r.player, "c": short(r.main_club), "pos": r.position,
    "vs": round(r.vote_pct, 2), "rk": int(r["rank"]), "g": int(r.goals), "a": int(r.assists),
    "min": int(r.minutes), "t": r.player_type, "ucl": int(r.ucl_win), "lg": int(r.league_title),
    "intl": int(r.intl_trophy), "tm": int(r.nominated_teammates), "w": bool(r.winner),
    "x": round(r.PC1, 3), "yy": round(r.PC2, 3),
} for _, r in m.iterrows()]
loadings = pd.read_csv(ROOT / "outputs/tables/pca_loadings.csv", index_col=0)
evr = pd.read_csv(ROOT / "outputs/tables/pca_explained_variance.csv", index_col=0)["explained_variance"]

data = {
    "nominees": nominees,
    "moves": moves[["player", "from", "to"]].to_dict("records"),
    "pca": {"evr": [round(evr["PC1"], 3), round(evr["PC2"], 3)],
            "loadings": {k: [round(v.PC1, 3), round(v.PC2, 3)] for k, v in loadings.iterrows()}},
    "bridges": {c: {"b": round(r.betweenness, 4), "deg": int(r.degree), "moves": int(r.moves)}
                for c, r in bridges.iterrows()},
}
html = (OUT / "template.html").read_text().replace("__DATA__", json.dumps(data, ensure_ascii=False))
(OUT / "ballon_dor_network.html").write_text(html)
print(f"{len(nominees)} nominee-years, {len(data['moves'])} moves, {len(html) / 1024:.0f} KB")
