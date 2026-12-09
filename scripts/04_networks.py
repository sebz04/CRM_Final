"""Three networks around Ballon d'Or nominees (2013-2025).

1. Nominee-club network (bipartite): who was nominated while at which club.
   Club weighted degree = total vote share won by that club's players.
2. Teammate network: nominees linked when nominated in the same year at the
   same main club. Degree feeds the regression (nominated_teammates).
3. Career-move network: clubs linked when a nominee played >= 900 minutes in a
   season for both (consecutive clubs, 2012/13-2025/26). Betweenness = bridges.
Outputs: outputs/figures/*.png, outputs/tables/*.csv, outputs/network.json
"""
import json
from pathlib import Path

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import pandas as pd
from networkx.algorithms import community

from clubnames import short

ROOT = Path(__file__).resolve().parents[1]
FIG, TAB = ROOT / "outputs/figures", ROOT / "outputs/tables"
TAB.mkdir(parents=True, exist_ok=True)

INK, MUTED, GRID = "#0b0b0b", "#52514e", "#d9d8d4"
POS_COLORS = {"Attack": "#2a78d6", "Midfield": "#eb6834", "Defender": "#1baf7a", "Goalkeeper": "#6250d6"}
ACCENT = "#2a78d6"
plt.rcParams.update({"font.family": "Helvetica", "font.size": 11, "axes.edgecolor": GRID,
                     "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED,
                     "axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 200})

m = pd.read_csv(ROOT / "data/processed/master.csv")
clubs = pd.read_csv(ROOT / "data/raw/tm/clubs.csv.gz").set_index("club_id")["name"]
LABEL_BOX = dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85)


def titles(ax, title, sub):
    ax.set_title(title, loc="left", fontsize=15, color=INK, pad=26)
    ax.text(0, 1.01, sub, transform=ax.transAxes, color=MUTED, fontsize=10, va="bottom")


def label(ax, pos, names, dy=0.0, **kw):
    for n in names:
        x, y = pos[n]
        ax.text(x, y + dy, n, ha="center", va="center", bbox=LABEL_BOX, zorder=5, **kw)


m["club"] = m.main_club.map(short)
n_years = m.year.nunique()

# ---------------------------------------------------------------- 1. nominee-club
B = nx.Graph()
for r in m.itertuples():
    B.add_node(r.player, kind="player", position=r.position)
    B.add_node(r.club, kind="club")
    if B.has_edge(r.player, r.club):
        B[r.player][r.club]["weight"] += r.vote_share
        B[r.player][r.club]["years"].append(r.year)
    else:
        B.add_edge(r.player, r.club, weight=r.vote_share, years=[r.year])

club_tab = (m.groupby("club").agg(nominations=("player", "size"), players=("player", "nunique"),
                                  vote_share_total=("vote_share", "sum"), winners=("winner", "sum"))
            .sort_values("vote_share_total", ascending=False))
club_tab["share_of_all_votes"] = club_tab.vote_share_total / n_years
club_tab.to_csv(TAB / "club_vote_share.csv")

# concentration: share of each year's votes going to the top-5 clubs of that year, and HHI
yr = m.groupby(["year", "club"]).vote_share.sum().reset_index()
conc = yr.groupby("year").vote_share.agg(
    top5=lambda s: s.nlargest(5).sum(), hhi=lambda s: (s ** 2).sum(), clubs="size").reset_index()
conc.to_csv(TAB / "club_concentration_by_year.csv", index=False)

# Figure: bipartite network
G1 = B.subgraph(max(nx.connected_components(B), key=len)).copy()
n_out = sum(1 for n, d in B.nodes(data=True) if d["kind"] == "club" and n not in G1)
clubs_in = [n for n, d in G1.nodes(data=True) if d["kind"] == "club"]
players_in = [n for n, d in G1.nodes(data=True) if d["kind"] == "player"]
pos = nx.kamada_kawai_layout(G1)
pos = nx.spring_layout(G1, pos=pos, k=0.09, iterations=60, seed=7)
fig, ax = plt.subplots(figsize=(13, 9.5))
nx.draw_networkx_edges(G1, pos, ax=ax, edge_color=GRID, width=0.7)
club_sizes = [80 + 1400 * np.sqrt(club_tab.loc[c, "vote_share_total"]) for c in clubs_in]
nx.draw_networkx_nodes(G1, pos, nodelist=clubs_in, node_size=club_sizes, node_color="#f3f2ef",
                       edgecolors=INK, linewidths=1.0, node_shape="s", ax=ax)
for p_, c in POS_COLORS.items():
    nodes = [n for n in players_in if G1.nodes[n]["position"] == p_]
    sizes = [14 + 700 * np.sqrt(sum(d["weight"] for _, _, d in G1.edges(n, data=True))) for n in nodes]
    nx.draw_networkx_nodes(G1, pos, nodelist=nodes, node_size=sizes, node_color=c, ax=ax,
                           edgecolors="white", linewidths=0.6, label=p_)
label(ax, pos, [c for c in club_tab.index[:10] if c in G1], fontsize=10, fontweight="bold", color=INK)
stars = [p_ for p_ in m.groupby("player").vote_share.sum().nlargest(6).index if p_ in G1]
for p_ in stars:
    x, y = pos[p_]
    ax.annotate(p_.split()[-1], (x, y), xytext=(8, -12), textcoords="offset points", fontsize=9,
                color=MUTED, bbox=LABEL_BOX, zorder=6)
ax.legend(title="Nominee position", frameon=False, loc="lower left", markerscale=0.5)
titles(ax, "Ballon d'Or nominees and their clubs, 2013–2025",
       "Squares = clubs, dots = players; size = total vote share. "
       f"{n_out} clubs with no shared nominees not shown.")
ax.axis("off")
fig.tight_layout()
fig.savefig(FIG / "fig1_nominee_club_network.png", bbox_inches="tight", facecolor="white")
plt.close(fig)

# Figure: top clubs by share of all votes
top = club_tab.head(10).iloc[::-1]
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(top.index, top.share_of_all_votes * 100, color=ACCENT, height=0.6)
for i, (v, w) in enumerate(zip(top.share_of_all_votes * 100, top.winners)):
    ax.text(v + 0.3, i, f"{v:.0f}%" + (f"  ·  {int(w)} win{'s' if w > 1 else ''}" if w else ""),
            va="center", color=INK, fontsize=10)
ax.set_xlabel("Share of all Ballon d'Or votes, 2013–2025 (%)")
ax.grid(axis="x", color=GRID, linewidth=0.6)
ax.set_axisbelow(True)
top5_share = club_tab.share_of_all_votes.head(5).sum()
ax.set_title(f"Five clubs won {top5_share:.0%} of all votes", loc="left", fontsize=14, color=INK)
fig.tight_layout()
fig.savefig(FIG / "fig2_club_vote_share.png", facecolor="white")
plt.close(fig)

# Figure: concentration over time (gap at 2020: no award)
fig, ax = plt.subplots(figsize=(8, 4.2))
for seg in (conc[conc.year <= 2019], conc[conc.year >= 2021]):
    ax.plot(seg.year, seg.top5 * 100, color=ACCENT, linewidth=2, marker="o", markersize=7,
            markeredgecolor="white")
ax.text(2020, 50, "no award\nin 2020", ha="center", color=MUTED, fontsize=9)
ax.set_ylim(0, 100)
ax.set_ylabel("Votes won by that year's top-5 clubs (%)")
ax.set_xticks(conc.year)
ax.tick_params(axis="x", labelsize=9)
ax.grid(axis="y", color=GRID, linewidth=0.6)
ax.set_title(f"Every year, five clubs take {conc.top5.min():.0%}–{conc.top5.max():.0%} of the votes",
             loc="left", fontsize=14, color=INK)
fig.tight_layout()
fig.savefig(FIG / "fig3_concentration_by_year.png", facecolor="white")
plt.close(fig)

# ---------------------------------------------------------------- 2. teammate network
T = nx.Graph()
for r in m.itertuples():
    T.add_node(r.player)
for (y, c), g in m.groupby(["year", "main_club_id"]):
    ps = g.player.tolist()
    for i in range(len(ps)):
        for j in range(i + 1, len(ps)):
            w = T[ps[i]][ps[j]]["weight"] + 1 if T.has_edge(ps[i], ps[j]) else 1
            T.add_edge(ps[i], ps[j], weight=w)
comms = community.greedy_modularity_communities(T, weight="weight")
player_tab = pd.DataFrame({
    "degree": dict(T.degree()), "weighted_degree": dict(T.degree(weight="weight")),
    "betweenness": nx.betweenness_centrality(T),
}).sort_values("betweenness", ascending=False)
player_tab["community"] = player_tab.index.map({p_: i for i, c in enumerate(comms) for p_ in c})
player_tab["total_vote_share"] = m.groupby("player").vote_share.sum()
player_tab.to_csv(TAB / "teammate_network_players.csv")

# ---------------------------------------------------------------- 3. career-move network
apps = pd.read_csv(ROOT / "data/raw/tm/appearances.csv.gz",
                   usecols=["player_id", "game_id", "player_club_id", "minutes_played", "competition_id"])
apps = apps[apps.player_id.isin(m.player_id.unique())]
games = pd.read_csv(ROOT / "data/raw/tm/games.csv.gz", usecols=["game_id", "season", "competition_type"])
apps = apps.merge(games, on="game_id")
apps = apps[apps.competition_type != "national_team_competition"]
spells = apps.groupby(["player_id", "season", "player_club_id"]).minutes_played.sum().reset_index()
spells = spells[spells.minutes_played >= 900].sort_values(["player_id", "season", "minutes_played"],
                                                         ascending=[True, True, False])
spells = spells.drop_duplicates(["player_id", "season"])
M = nx.Graph()
moves = []
for pid, g in spells.groupby("player_id"):
    seq = [c for i, c in enumerate(g.player_club_id) if i == 0 or c != g.player_club_id.iloc[i - 1]]
    for a, b in zip(seq, seq[1:]):
        a_, b_ = short(clubs.get(a, str(a))), short(clubs.get(b, str(b)))
        moves.append((pid, a_, b_))
        w = M[a_][b_]["weight"] + 1 if M.has_edge(a_, b_) else 1
        M.add_edge(a_, b_, weight=w)
pname = m.drop_duplicates("player_id").set_index("player_id").player
pd.DataFrame(moves, columns=["player_id", "from", "to"]).assign(player=lambda d: d.player_id.map(pname)) \
    .to_csv(TAB / "nominee_moves.csv", index=False)
bet = nx.betweenness_centrality(M)
move_comms = community.greedy_modularity_communities(M, weight="weight")
club_net = pd.DataFrame({"degree": dict(M.degree()), "moves": dict(M.degree(weight="weight")),
                         "betweenness": bet}).sort_values("betweenness", ascending=False)
club_net["community"] = club_net.index.map({c: i for i, cs in enumerate(move_comms) for c in cs})
club_net.to_csv(TAB / "career_move_network_clubs.csv")

core = nx.k_core(M.subgraph(max(nx.connected_components(M), key=len)).copy(), 2)
pos = nx.kamada_kawai_layout(core)
fig, ax = plt.subplots(figsize=(12, 8.5))
nx.draw_networkx_edges(core, pos, ax=ax, edge_color=GRID,
                       width=[0.8 + 1.2 * core[a][b]["weight"] for a, b in core.edges()])
sizes = [40 + 4000 * bet.get(c, 0) for c in core.nodes()]
top_b = club_net.head(6).index
colors = [ACCENT if c in top_b else "#9a9893" for c in core.nodes()]
nx.draw_networkx_nodes(core, pos, node_size=sizes, node_color=colors, edgecolors="white",
                       linewidths=0.8, ax=ax)
lab = club_net[club_net.index.isin(core.nodes())].head(12).index
label(ax, pos, lab, fontsize=9, color=INK)
titles(ax, "Where elite players move: clubs linked by nominees who played for both",
       "Size = betweenness (how often a club sits between others). Blue = top-6 bridges. "
       "Clubs with only one link hidden.")
ax.axis("off")
fig.tight_layout()
fig.savefig(FIG / "fig4_career_move_network.png", bbox_inches="tight", facecolor="white")
plt.close(fig)

# Figure: directed flows - which clubs import vs export nominee talent
mv = pd.DataFrame(moves, columns=["player_id", "from", "to"])
flow = pd.concat([mv.groupby("to").size().rename("arrived"), mv.groupby("from").size().rename("left")],
                 axis=1).fillna(0).astype(int)
flow["net"] = flow.arrived - flow.left
flow.sort_values("net", ascending=False).to_csv(TAB / "career_move_flows.csv")
show = flow[(flow.arrived + flow.left) >= 9].sort_values("net")
fig, ax = plt.subplots(figsize=(9, 6))
y = np.arange(len(show))
ax.barh(y, -show.left, color="#eb6834", height=0.62, label="Nominees who left")
ax.barh(y, show.arrived, color=ACCENT, height=0.62, label="Nominees who arrived")
for yi, r in zip(y, show.itertuples()):
    ax.text(r.arrived + 0.4, yi, f"net {r.net:+d}", va="center", fontsize=9, color=INK)
ax.set_yticks(y); ax.set_yticklabels(show.index)
ax.axvline(0, color=INK, lw=0.8)
ax.set_xlabel("Number of nominee moves, 2012/13–2025/26 (left of 0 = departures, right = arrivals)")
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{abs(int(v))}"))
ax.grid(axis="x", color=GRID, lw=0.6); ax.set_axisbelow(True)
ax.legend(frameon=False, loc="lower right", fontsize=9)
titles(ax, "Destinations and launchpads",
       "Clubs with 9+ moves by future or past Ballon d'Or nominees. Net = arrivals minus departures.")
fig.tight_layout()
fig.savefig(FIG / "fig4b_destinations_launchpads.png", facecolor="white")
plt.close(fig)

# network JSON for the optional interactive page
json.dump({
    "nodes": [{"id": n, "kind": d["kind"], "position": d.get("position"),
               "vote_share": float(club_tab.loc[n, "vote_share_total"]) if d["kind"] == "club"
               else float(m[m.player == n].vote_share.sum())} for n, d in B.nodes(data=True)],
    "links": [{"source": a, "target": b, "weight": float(d["weight"]), "years": d["years"]}
              for a, b, d in B.edges(data=True)],
}, open(ROOT / "outputs/network.json", "w"))

print("Top clubs:\n", club_tab.head(10).round(3).to_string())
print("\nConcentration:\n", conc.round(3).to_string())
print("\nTeammate network: nodes", T.number_of_nodes(), "edges", T.number_of_edges(),
      "communities", len(comms))
print(player_tab.head(8).round(3).to_string())
print("\nCareer-move network: nodes", M.number_of_nodes(), "edges", M.number_of_edges())
print(club_net.head(10).round(3).to_string())
print(flow.sort_values("net").to_string())
