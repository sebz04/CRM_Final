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

## Slide 5 — What kind of players get nominated? (A · about 2 min)

**Figure:** `fig5_pca_clusters.png` · optional live demo: interactive page → *Player types* view

**On slide:** *"Complete attackers" are 15% of nominees but 7 of 12 winners*

**Say:**

*The problem*
> "Before we can ask whether stats or trophies win the vote, we need a fair way to describe a player's stats. We collected ten of them for every nominee: goals, assists, goals per 90 minutes, assists per 90, league goals, league assists, Champions League goals and assists, Champions League minutes, total minutes, and cards.
> The trouble is that many of these say the same thing. A player with lots of goals also has lots of league goals and a high goals-per-90. If we hand all ten to a model, it counts the same talent three times, and it can't tell which one actually matters."

*PCA: squeezing ten stats into two scores*
> "So we used a technique called PCA, short for principal component analysis. The idea is simple: find the few directions that capture most of the differences between players, and summarize each player with a score on each one.
> Think of a school report card with ten grades. You could boil it down to two numbers: an overall grade, and whether the student leans toward math or toward writing. You lose some detail, but you keep the big picture.
> That's what PCA did here. First we put every stat on the same scale, so minutes, which run into the thousands, don't drown out goals, which run into the tens. Then PCA found two scores. The first is *overall attacking output*: how much a player produces in total. It captures 46% of the differences between nominees. The second is *scorer versus creator*: does a player mostly finish chances, or mostly set them up for others? That adds another 18%. Together, two numbers keep about two-thirds of what ten stats were telling us.
> That gives us this map. Further right means more attacking output. Higher up means more of a scorer, lower down more of a creator. Each dot is one nominee in one year, and bigger dots got more votes."

*K-means: letting the data sort players into groups*
> "Next we wanted to know: are there natural *types* of nominee? For that we used k-means clustering.
> K-means works like this. You tell it how many groups you want, say four. It drops four markers on the map, assigns every player to the nearest marker, moves each marker to the middle of its group, and repeats until nothing changes. What's left are groups of players whose stat profiles look alike.
> We tried two to seven groups. The fit scores were about the same for two, three and four, so we chose four because those groups were the easiest to describe in soccer terms."

*Why this way*
> "One important detail: neither PCA nor k-means ever saw the votes. They only looked at stats. So the player types aren't shaped by who won, which means we can then check fairly how each type actually did in the voting."

*What we found*
> "Here are the four types:
> - **Complete attackers** score *and* create: about 30 goals and 20 assists in a typical year. They are only 15% of nominees, but they won 7 of the 12 awards and averaged 9.4% of the vote.
> - **Pure scorers** score a lot but create less: about 34 goals and 8 assists. They won 3 times, all Messi and Ronaldo seasons.
> - **Supporting attackers and midfielders** contribute in both directions but at a lower level. Average vote share: just over 1%.
> - **Defenders, keepers and deep midfielders** produce few goals or assists. They are the biggest group, a third of all nominees, but average under 2% of the vote.
> The two winners outside the attacking groups are Luka Modrić in 2018 and Rodri in 2024. They're exactly the cases people point to when they say the Ballon d'Or is really a team award. So in this picture, the trophy mostly goes to complete attackers, and the exceptions are rare. The two PCA scores also become the 'individual stats' in our regression on the next slides."

**Optional live demo (about 20 seconds):** open the interactive page → *Player types*. Point at the gold-ringed winners on the right. Switch *Color by* to *Position* to show how far the types match positions. Search *Rodri*, then *Luka Modrić*, to highlight the two exceptions. Leave *Stat arrows* on: goals point up and right, assists down and right, which shows what the two axes mean.

**Caveats to mention if asked:**
- The types partly mirror positions. Pure scorers are almost all forwards, but the "defenders, keepers & deep mids" group also holds 48 midfielders.
- The two-score map leaves out about a third of the variation in the stats. The regression uses a third PCA score as well (minutes and Champions League usage).
- K-means always returns the number of groups you ask for. The groups are a useful summary, not a law of nature: the fit scores for 2–4 groups were similar (silhouette ≈ 0.33).
- Our stats are attack-heavy (no free tackling or passing data), which is partly why defenders bunch together.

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
