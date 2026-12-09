"""PCA + clustering of nominee stat profiles, then regression on vote share.

PCA uses individual performance stats only (team outcomes are kept separate so
the regression can compare "individual" vs "team" blocks).
Outputs: outputs/figures/fig5-8*.png, outputs/tables/*.csv / *.txt
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[1]
FIG, TAB = ROOT / "outputs/figures", ROOT / "outputs/tables"

INK, MUTED, GRID = "#0b0b0b", "#52514e", "#d9d8d4"
SERIES = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4"]
plt.rcParams.update({"font.family": "Helvetica", "font.size": 11, "axes.edgecolor": GRID,
                     "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED,
                     "axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 200})


def titles(ax, title, sub=None):
    ax.set_title(title, loc="left", fontsize=14, color=INK, pad=24 if sub else 10)
    if sub:
        ax.text(0, 1.01, sub, transform=ax.transAxes, color=MUTED, fontsize=9.5, va="bottom")


m = pd.read_csv(ROOT / "data/processed/master.csv")
m["pos_group"] = m.position.replace({"Attack": "Forward", "Midfield": "Midfielder",
                                     "Defender": "Defender/GK", "Goalkeeper": "Defender/GK"})
m["vote_pct"] = m.vote_share * 100

# ------------------------------------------------------------------ PCA
STATS = ["goals", "assists", "g90", "a90", "league_goals", "league_assists",
         "cl_ga", "cl_minutes", "minutes", "cards"]
X = StandardScaler().fit_transform(m[STATS])
pca = PCA().fit(X)
scores = pca.transform(X)
for i in range(3):
    m[f"PC{i+1}"] = scores[:, i]
load = pd.DataFrame(pca.components_[:3].T, index=STATS, columns=["PC1", "PC2", "PC3"])
# orient: PC1 positive = more goals; PC2 positive = more minutes
if load.loc["goals", "PC1"] < 0:
    load["PC1"] *= -1; m["PC1"] *= -1
if load.loc["minutes", "PC2"] < 0:
    load["PC2"] *= -1; m["PC2"] *= -1
if load.loc["assists", "PC3"] < 0:
    load["PC3"] *= -1; m["PC3"] *= -1
evr = pca.explained_variance_ratio_
load.round(3).to_csv(TAB / "pca_loadings.csv")
pd.Series(evr, index=[f"PC{i+1}" for i in range(len(evr))], name="explained_variance").round(4).to_csv(TAB / "pca_explained_variance.csv")

# ------------------------------------------------------------------ clustering
Z = m[["PC1", "PC2", "PC3"]].values
sil = {k: silhouette_score(Z, KMeans(k, n_init=20, random_state=0).fit_predict(Z)) for k in range(2, 8)}
inertia = {k: KMeans(k, n_init=20, random_state=0).fit(Z).inertia_ for k in range(1, 9)}
K = 4  # chosen below from silhouette/elbow; see printout
km = KMeans(K, n_init=50, random_state=0).fit(Z)
m["cluster"] = km.labels_
prof = m.groupby("cluster")[STATS + ["vote_pct", "winner"]].mean()


def name_cluster(r):
    if r.goals + r.assists == (prof.goals + prof.assists).max():
        return "Complete attackers"
    if r.g90 == prof.g90.max():
        return "Pure scorers"
    if r.goals == prof.goals.min():
        return "Defenders, keepers & deep mids"
    return "Supporting attackers & mids"


names = {c: name_cluster(prof.loc[c]) for c in prof.index}
m["player_type"] = m.cluster.map(names)
type_tab = m.groupby("player_type").agg(
    n=("player", "size"), mean_vote_pct=("vote_pct", "mean"), median_vote_pct=("vote_pct", "median"),
    winners=("winner", "sum"), goals=("goals", "mean"), assists=("assists", "mean"),
    minutes=("minutes", "mean"), ucl_win=("ucl_win", "mean")).round(2)
type_tab.to_csv(TAB / "cluster_profiles.csv")
pos_x = pd.crosstab(m.player_type, m.position)
pos_x.to_csv(TAB / "cluster_vs_position.csv")

# Figure 5: PCA map with clusters
order = type_tab.sort_values("mean_vote_pct", ascending=False).index.tolist()
col = {t: SERIES[i] for i, t in enumerate(order)}
fig, ax = plt.subplots(figsize=(10, 7))
for t in order:
    d = m[m.player_type == t]
    ax.scatter(d.PC1, d.PC2, s=18 + d.vote_pct * 28, color=col[t], alpha=0.8, edgecolor="white",
               linewidth=0.8, label=f"{t} (n={len(d)}, avg {d.vote_pct.mean():.1f}% of votes)")
w = m[m.winner]
ax.scatter(w.PC1, w.PC2, s=18 + w.vote_pct * 28, facecolor="none", edgecolor=INK, linewidth=1.4)
for r in w.itertuples():
    ax.annotate(f"{r.player.split()[-1]} {str(r.year)[2:]}", (r.PC1, r.PC2), xytext=(6, 4),
                textcoords="offset points", fontsize=8, color=INK)
ax.axhline(0, color=GRID, lw=0.8); ax.axvline(0, color=GRID, lw=0.8)
ax.set_xlabel(f"PC1: overall attacking output ({evr[0]:.0%} of variation)")
ax.set_ylabel(f"PC2: scorer (up) vs. creator (down) ({evr[1]:.0%})")
ax.legend(frameon=False, fontsize=9, loc="upper left", title="Player type (k-means)", title_fontsize=9)
titles(ax, "Four types of Ballon d'Or nominee",
       "Each dot is a nominee-year; size = vote share; black rings = winners.")
fig.tight_layout()
fig.savefig(FIG / "fig5_pca_clusters.png", facecolor="white")
plt.close(fig)

# ------------------------------------------------------------------ regression
m["log_mv"] = np.log(m.market_value_m)
base = "vote_pct ~ "
ind = "PC1 + PC2 + PC3"
team = "ucl_win + league_title + intl_trophy"
ctx = "nominated_teammates + C(pos_group, Treatment('Forward')) + age + C(year)"
specs = {
    "1 Individual stats": f"{base}{ind} + C(year)",
    "2 Team trophies": f"{base}{team} + C(year)",
    "3 Individual + team": f"{base}{ind} + {team} + C(year)",
    "4 Full": f"{base}{ind} + {team} + {ctx}",
    "5 Full + position×UCL": f"{base}{ind} + {team} + {ctx} + C(pos_group, Treatment('Forward')):ucl_win",
}
fits = {k: smf.ols(f, data=m).fit(cov_type="HC3") for k, f in specs.items()}
year_only = smf.ols("vote_pct ~ C(year)", data=m).fit().rsquared


def keep(name):
    return not name.startswith("C(year)") and name != "Intercept"


rows = []
for k, f in fits.items():
    for v in f.params.index:
        if keep(v):
            rows.append({"model": k, "term": v, "coef": f.params[v], "se": f.bse[v], "p": f.pvalues[v]})
coef_tab = pd.DataFrame(rows)
coef_tab.round(4).to_csv(TAB / "regression_coefficients.csv", index=False)
fit_tab = pd.DataFrame({k: {"n": int(f.nobs), "R2": f.rsquared, "adj_R2": f.rsquared_adj,
                            "R2_beyond_year": f.rsquared - year_only} for k, f in fits.items()}).T
fit_tab.round(3).to_csv(TAB / "regression_fit.csv")
with open(TAB / "regression_full_summary.txt", "w") as fh:
    for k, f in fits.items():
        fh.write(f"===== {k} =====\n{f.summary()}\n\n")

# robustness: without Messi & Ronaldo; log outcome; post-2022 × UCL
no_mr = m[~m.player.isin(["Lionel Messi", "Cristiano Ronaldo"])]
rob = {
    "Full, excl. Messi & Ronaldo": smf.ols(specs["4 Full"], data=no_mr).fit(cov_type="HC3"),
    "Full, log(vote %)": smf.ols(specs["4 Full"].replace("vote_pct", "np.log(vote_pct + 0.1)"),
                                 data=m).fit(cov_type="HC3"),
    "Full + post2022×UCL": smf.ols(specs["4 Full"] + " + post2022:ucl_win", data=m).fit(cov_type="HC3"),
}
rob_rows = []
for k, f in rob.items():
    for v in ["PC1", "ucl_win", "league_title", "intl_trophy", "nominated_teammates", "post2022:ucl_win"]:
        if v in f.params:
            rob_rows.append({"model": k, "term": v, "coef": f.params[v], "p": f.pvalues[v]})
pd.DataFrame(rob_rows).round(4).to_csv(TAB / "regression_robustness.csv", index=False)

# variance decomposition: unique vs shared R2 (beyond year effects)
r_ind = fits["1 Individual stats"].rsquared - year_only
r_team = fits["2 Team trophies"].rsquared - year_only
r_both = fits["3 Individual + team"].rsquared - year_only
decomp = {"Individual only": r_both - r_team, "Shared (overlap)": r_ind + r_team - r_both,
          "Team only": r_both - r_ind, "Unexplained": 1 - year_only - r_both}
pd.Series(decomp).round(3).to_csv(TAB / "variance_decomposition.csv")

# Figure 6: R2 ladder - how much each block of variables explains
ladder = pd.Series({
    "Team trophies only\n(UCL, league, international)": fits["2 Team trophies"].rsquared,
    "Individual stats only\n(PCA scores)": fits["1 Individual stats"].rsquared,
    "Individual + team": fits["3 Individual + team"].rsquared,
    "+ position, age,\nnominated teammates": fits["4 Full"].rsquared,
})
fig, ax = plt.subplots(figsize=(9, 4))
cols = ["#eb6834", "#2a78d6", "#6a9fe0", "#9ec5f0"]
ax.barh(ladder.index[::-1], ladder.values[::-1] * 100, color=cols[::-1], height=0.6)
for i, v in enumerate(ladder.values[::-1]):
    ax.text(v * 100 + 0.6, i, f"{v:.0%}", va="center", color=INK, fontsize=11)
ax.set_xlabel("Share of variation in vote share explained (R²)")
ax.set_xlim(0, 50)
ax.grid(axis="x", color=GRID, lw=0.6); ax.set_axisbelow(True)
titles(ax, "Stats explain 3× more of the vote than trophies",
       "OLS with year fixed effects; year effects alone explain ~0%")
fig.tight_layout()
fig.savefig(FIG / "fig6_r2_ladder.png", facecolor="white")
plt.close(fig)

# Figure 7: coefficient plot, full model
full = coef_tab[coef_tab.model == "4 Full"].copy()
LABELS = {"PC1": "Attacking output (PC1, +1 SD)", "PC2": "Scorer vs. creator tilt (PC2, +1 SD)",
          "PC3": "Minutes & UCL usage (PC3, +1 SD)", "ucl_win": "Won Champions League",
          "league_title": "Won league title", "intl_trophy": "Won international trophy",
          "nominated_teammates": "Each nominated teammate", "age": "Age (+1 year)",
          "C(pos_group, Treatment('Forward'))[T.Midfielder]": "Midfielder (vs forward)",
          "C(pos_group, Treatment('Forward'))[T.Defender/GK]": "Defender/GK (vs forward)"}
full["label"] = full.term.map(LABELS)
full = full.dropna(subset=["label"]).iloc[::-1]
fig, ax = plt.subplots(figsize=(9, 5.5))
y = np.arange(len(full))
sig = full.p < 0.05
ax.errorbar(full.coef, y, xerr=1.96 * full.se, fmt="none", ecolor=MUTED, elinewidth=1.4, capsize=0)
ax.scatter(full.coef[sig], y[sig], s=60, color="#2a78d6", zorder=3, label="p < 0.05")
ax.scatter(full.coef[~sig], y[~sig], s=60, facecolor="white", edgecolor="#2a78d6", lw=1.5, zorder=3,
           label="not significant")
ax.axvline(0, color=INK, lw=0.8)
ax.set_yticks(y); ax.set_yticklabels(full.label)
ax.set_xlabel("Change in vote share (percentage points), 95% CI")
ax.legend(frameon=False, loc="lower right", fontsize=9)
ax.grid(axis="x", color=GRID, lw=0.6); ax.set_axisbelow(True)
titles(ax, "What moves the vote, holding everything else constant",
       f"OLS with year fixed effects, robust SEs · n = {int(fits['4 Full'].nobs)} · "
       f"R² = {fits['4 Full'].rsquared:.2f}")
fig.tight_layout()
fig.savefig(FIG / "fig7_coefficients.png", facecolor="white")
plt.close(fig)

# Figure 8: interaction - the Champions League "bonus" for each position
f5 = fits["5 Full + position×UCL"]
P = "C(pos_group, Treatment('Forward'))"
bonus = []
for pg, expr in [("Forward", "ucl_win = 0"),
                 ("Midfielder", f"ucl_win + {P}[T.Midfielder]:ucl_win = 0"),
                 ("Defender/GK", f"ucl_win + {P}[T.Defender/GK]:ucl_win = 0")]:
    t = f5.t_test(expr)
    lo, hi = t.conf_int()[0]
    bonus.append({"position": pg, "bonus": float(t.effect[0]), "lo": lo, "hi": hi, "p": float(t.pvalue)})
bonus = pd.DataFrame(bonus)
bonus.round(3).to_csv(TAB / "ucl_bonus_by_position.csv", index=False)
fig, ax = plt.subplots(figsize=(8, 3.6))
y = np.arange(len(bonus))[::-1]
ax.errorbar(bonus.bonus, y, xerr=[bonus.bonus - bonus.lo, bonus.hi - bonus.bonus], fmt="none",
            ecolor=MUTED, elinewidth=1.4)
ax.scatter(bonus.bonus, y, s=80, color="#2a78d6", zorder=3)
for yi, r in zip(y, bonus.itertuples()):
    ax.text(r.bonus, yi + 0.22, f"{r.bonus:+.1f} pts", ha="center", fontsize=10, color=INK)
ax.axvline(0, color=INK, lw=0.8)
ax.set_yticks(y); ax.set_yticklabels(bonus.position)
ax.set_ylim(-0.6, len(bonus) - 0.3)
ax.set_xlabel("Extra vote share from winning the Champions League (percentage points), 95% CI")
ax.grid(axis="x", color=GRID, lw=0.6); ax.set_axisbelow(True)
titles(ax, "The Champions League bonus goes to forwards",
       "Same stats, same everything else: what a UCL win adds, by position (interaction model)")
fig.tight_layout()
fig.savefig(FIG / "fig8_interaction_position_ucl.png", facecolor="white")
plt.close(fig)

m.to_csv(ROOT / "data/processed/master_with_pca.csv", index=False)
print("Explained variance:", np.round(evr[:5], 3))
print(load.round(2).to_string())
print("\nSilhouette:", {k: round(v, 3) for k, v in sil.items()})
print("Inertia:", {k: round(v) for k, v in inertia.items()})
print("\n", type_tab.to_string()); print(pos_x.to_string())
print("\n", fit_tab.round(3).to_string())
print("\n", coef_tab[coef_tab.model.str[0].isin(["4", "5"])].round(3).to_string())
print("\nDecomp:", {k: round(v, 3) for k, v in decomp.items()}, "year-only R2", round(year_only, 3))
print("\n", pd.DataFrame(rob_rows).round(3).to_string())
print("\n", bonus.round(3).to_string())
