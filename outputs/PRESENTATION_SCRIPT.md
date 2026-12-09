# Is the Ballon d'Or a Team Award in Disguise?

Slide-by-slide content and speaker script · target 6–7 minutes · two presenters (A and B)
All figures are in `outputs/figures/`. All numbers come from `outputs/tables/`.

---

## Slide 1 — Title & question (A · 30s)

**On slide:** *Is the Ballon d'Or a team award in disguise?* · Men's Ballon d'Or, 2013–2025

**Say:**
> "Every year, fans argue about whether the Ballon d'Or rewards the best *player* or the best *team*. Modrić won in 2018 with two goals. Rodri won in 2024 as a defensive midfielder. So we asked: once you account for a player's own numbers, how much do team trophies actually move the vote? We don't know the answer going in, and that's why it's worth testing."

---

## Slide 2 — Data & research design (A · 50s)

**On slide (bullets):**
- **12 editions** (2013–2025; no award in 2020) → **339 nominee-years, 155 players, 35 clubs**
- **Outcome:** each nominee's *share of that year's votes*. Raw points become shares because the scoring changed (FIFA format 2013–15, points from 2016)
- **Individual stats:** Transfermarkt match data (goals, assists, per-90 rates, Champions League output, minutes, cards), counted inside each award's eligibility window (Nov–Oct before 2022, Aug–Jul season from 2022)
- **Team trophies:** league titles and Champions League results *computed from match results*; international trophies hand-coded
- **Validity checks:** every nominee matched to an ID (339/339); trophies checked against known winners; two bugs found and fixed

**Say:**
> "We scraped the official vote tables from Wikipedia and joined them to about 1.9 million Transfermarkt match appearances. The key construct is vote *share*: it makes years comparable even though the scoring system changed. Stats are counted only inside each award's eligibility window. The 2022 switch to season-based voting means the window changes, so we model that too."

---

## Slide 3 — Network 1: where nominees come from (B · 60s)

**Figures:** `fig1_nominee_club_network.png` (main) + `fig2_club_vote_share.png` (side)

**On slide:** *Five clubs won 80% of all votes. Real Madrid alone: 30%.*

**Say:**
> "First we built a network linking every nominee to the club they played for. The picture is very concentrated. Real Madrid and Barcelona sit at the center: together they won more than half of all Ballon d'Or votes in this period. Add PSG, Bayern and Man City and you get 80%. And it isn't a phase: every single year, that year's top five clubs take between 85 and 98 percent of the votes."

*(Optional backup: `fig3_concentration_by_year.png`)*

---

## Slide 4 — Network 2: how elite players move (B · 50s)

**Figures:** `fig4b_destinations_launchpads.png` (main, easiest to read) · `fig4_career_move_network.png` or the interactive page's *Career moves* view (optional)

**On slide:** *Destinations: PSG (+8), Milan (+6), Man United, Man City (+5). Launchpads: Dortmund (−5), Monaco (−3).*

**How the network is built (one sentence on the slide or said aloud):** clubs are linked when a past or future nominee played at least 900 minutes for one club and then the other. That gives 283 moves among 93 clubs, 2012/13–2025/26.

**Say:**
> "Second network: we followed the careers of every nominee and linked two clubs whenever a nominee moved from one to the other: 283 moves in total. Adding direction gives each club a role. PSG is the biggest *destination*: 19 nominees arrived, including Messi, Neymar, Mbappé and Dembélé. Dortmund is the clearest *launchpad*: Lewandowski, Hummels and Götze left for Bayern, and Haaland and Gündoğan left for Man City. Some routes repeat: Barcelona to PSG three times, Dortmund to Bayern three times, Chelsea to Real Madrid three times. Betweenness picks out the *bridges*, the clubs that connect many different parts of the network. Man United and Napoli top that list for opposite reasons. Man United is a second stop for stars who already peaked, like Ronaldo, Ibrahimović, Cavani and Di María, who then move on. Napoli buys from outside the elite (Lille, Genk, Rubin Kazan) and sells into it (PSG, Chelsea, Bayern). Real Madrid wins the most votes but isn't a bridge, because players finish their careers there rather than pass through.
> We also built a *teammate network*: nominees linked when they were nominated in the same year from the same club. Its number of links per player goes into the regression."

**Caveat if asked:** moves include ones before *and* after a player's nomination (e.g. Ronaldo to Man United in 2021), so "destination" describes the club's role across careers, not just at peak. Betweenness rankings are sensitive in a network this small: Man United (0.136) and Napoli (0.123) are close.

---

## Slide 5 — What kind of players get nominated? (A · 50s)

**Figure:** `fig5_pca_clusters.png`

**On slide:** *"Complete attackers" are 15% of nominees but 7 of 12 winners*

**Say:**
> "We had ten overlapping stats, so we used PCA to compress them. The first component is overall attacking output and explains 46% of the variation. The second separates scorers from creators. Then k-means found four player types. 'Complete attackers', who both score *and* assist, are only 15% of nominees but produced 7 of the 12 winners. The two clear exceptions are Modrić and Rodri, and they're exactly the cases people point to when they call it a team award."

**Caveat to mention if asked:** clusters partly mirror positions. Pure scorers are almost all forwards, but the 'defenders & keepers' group also holds 48 deep midfielders.

---

## Slide 6 — How much do stats vs trophies explain? (B · 50s)

**Figure:** `fig6_r2_ladder.png`

**On slide:** *Stats explain 25% of the vote; trophies 8%. Together: 36%.*

**Say:**
> "Now the main test. We regressed vote share on blocks of variables, with year effects. Team trophies on their own (Champions League, league title, international trophy) explain 8% of the variation in votes. Individual stats alone explain 25%, about three times as much. Combined, 36%, and with position, age and teammates, 40%. So stats are the bigger driver. But trophies add real information on top of them, so it's not *purely* an individual award."

---

## Slide 7 — What actually moves the vote? (A · 60s)

**Figure:** `fig7_coefficients.png`

**On slide (three takeaways):**
1. **International trophy: +4.3 points.** The strongest team factor; holds in every robustness check
2. **League title: zero.** No detectable effect in any model
3. **Nominated teammates: +0.5 points each.** Teammates *lift* each other; they don't split the vote

**Say:**
> "Holding stats constant, here's what moves the needle. Winning a World Cup, Euro or Copa América adds about four percentage points of vote share, the biggest trophy effect and very stable. Winning your league adds essentially nothing. Surprisingly, each additional nominated teammate *raises* your share by about half a point, so there's a halo effect, not vote-splitting. The Champions League effect is positive but uncertain on average, and the next slide shows why."

---

## Slide 8 — Interaction: who gets the Champions League bonus? (B · 40s)

**Figure:** `fig8_interaction_position_ucl.png`

**On slide:** *A Champions League win adds ~6 points for forwards and nothing for defenders/keepers*

**Say:**
> "We tested whether the Champions League effect depends on position. It does: for forwards, winning it adds about six points of vote share. For midfielders it's smaller, and for defenders and keepers it's zero. So team success gets defenders onto the *shortlist* (31% of defender and keeper nominees came from Champions League winners, versus 16% of forwards), but it doesn't get them *votes*."

---

## Slide 9 — Answer & implications (A · 40s)

**On slide:**
- **Not a team award in disguise, but not purely individual either.** Stats drive about 3× more of the vote than trophies
- Trophies that matter: **international** ones, and the **Champions League for forwards**. League titles don't
- Elite clubs dominate through *who they sign* and *teammate halo*: five clubs, 80% of votes

**Say:**
> "So our answer: the Ballon d'Or is mostly about individual output, but it's filtered through a few elite clubs, and a big international trophy or a Champions League run as a forward gives a real boost. For a player, the message is to score and create, and ideally do it at a club full of other nominees. For voters and critics, the finding that league titles count for nothing is worth debating."

---

## Slide 10 — Limitations (B · 30s)

**On slide:**
- **Association, not causation.** Great players join great teams, so the two are hard to separate
- **Stats are attack-heavy.** No free defensive data (tackles, xG), so defenders are under-measured. Understat was not accessible
- **No national-team appearances** in the data before 2025: only the trophy indicator, not tournament performance
- **Small sample.** 339 rows; Messi and Ronaldo are influential (results hold without them, but effects shrink)
- Positions are Transfermarkt's *current* labels; minor drift

**Say:**
> "Quick limitations. This is association, not causation. Our stats favor attackers because free defensive data doesn't exist at this scale. And with 339 rows and two all-time outliers, we checked that results hold without Messi and Ronaldo. They do, though the effects get smaller."

---

## Q&A prep

| Likely question | Answer |
|---|---|
| Why 2013? | Free Transfermarkt match data starts with the 2012/13 season |
| Why vote share, not rank? | Share keeps magnitude (winning by a landslide ≠ winning narrowly) and fixes the scoring change. A log-share version gives the same conclusions |
| Why PCA? | The ten stats are highly correlated (goals ↔ league goals ↔ goals/90). PCA prevents that overlap from muddying the regression and gives a 2-D map for clustering |
| Why k = 4? | Silhouette scores were flat (≈0.33) for k = 2–4. We chose 4 because those groups are the most interpretable |
| Is the teammate effect just "good team"? | We control for trophies and stats. It still holds without Messi/Ronaldo and with a log outcome, but a residual "strong team" effect can't be ruled out |
| Did the 2022 rule change matter? | We tested post-2022 × Champions League: no change (p = 0.77) |
| Why is "Defender/GK" positive in the coefficient chart? | It's relative to a forward *with the same stats*. A defender with modest attacking numbers gets more votes than a forward with those same numbers. It isn't saying defenders get more votes overall (they average 1.5% vs 5.3%) |

## Robustness summary (from `outputs/tables/regression_robustness.csv`)

| Effect | Main model | Excl. Messi & Ronaldo | Log outcome | + post-2022×UCL |
|---|---|---|---|---|
| Attacking output (PC1) | +2.3*** | +1.0*** | ✓*** | +2.3*** |
| International trophy | +4.3** | +2.3* | ✓*** | +4.3** |
| Nominated teammates | +0.5* | +0.4* | ✓** | +0.5* |
| Champions League win | +2.7 (p=.08) | +1.8 (ns) | ns | +2.5 (ns) |
| League title | 0.1 (ns) | 0.5 (ns) | p=.09 | 0.0 (ns) |

\* p<.05 · \*\* p<.01 · \*\*\* p<.001

## Reproduce

```bash
.venv/bin/python scripts/01_scrape_ballondor.py      # needs data/raw/wiki/*.html
.venv/bin/python scripts/02_match_players.py
.venv/bin/python scripts/03_build_features.py
.venv/bin/python scripts/04_networks.py
.venv/bin/python scripts/05_pca_cluster_regression.py
```
