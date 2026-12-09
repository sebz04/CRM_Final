# Ballon d'Or Project — Task Tracker

**Research question:** Is the Ballon d'Or a team award in disguise?
**Scope:** Men's Ballon d'Or, 2013–2025 (no 2020 edition), top-30 nominees (~340 player-years)
**Deadline:** Presentation 2026-12-09, 2:00 PM · Target: analysis done ~midnight 2026-12-08
**Talk:** 5–7 min — Networks (~2) → Player types (~1.5) → What wins (~2) → Takeaways (~1)

Legend: `[x]` done · `[ ]` to do · `[~]` in progress · `[-]` dropped (with reason)

---

## 0. Setup
- [x] Create TASKS.md
- [x] Set up project folders (`data/raw`, `data/processed`, `scripts`, `outputs/figures`)
- [x] Check Python environment — created `.venv` with pandas, networkx, scikit-learn, statsmodels, matplotlib, bs4, lxml

## 1. Data collection  ⏱ checkpoint with team after this section (~45 min)
- [x] Scrape Ballon d'Or nominee tables from Wikipedia (player, club, nationality, position, points), 2013–2025 — `scripts/01_scrape_ballondor.py`, 339 rows
- [x] Normalize points → within-year vote share (handle 2013–15 FIFA format)
- [x] Download Transfermarkt data (dcaribou snapshot to 6 Jul 2026): appearances, players, games, clubs, club_games, player_valuations, game_events — coverage starts 2012/13
- [-] Understat data (xG, xA, key passes) — dropped: no public download; scraping its hidden endpoints was blocked. Replaced with a richer Transfermarkt feature set (competition splits, per-90 rates, team results, market value, age)
- [x] Derive team trophies: league champions + UCL winners/stage computed from match data (all verified vs. known winners); international trophies hand-coded (WC/Euro/Copa/AFCON)
- [x] Match nominees across sources — 339/339 matched (`scripts/02_match_players.py`); 1 wrong same-name pick (Marcelo 2018) caught by club check and fixed
- [x] Build master dataset — `data/processed/master.csv` via `scripts/03_build_features.py` (windows: Nov–Oct pre-2022, Aug–Jul from 2022)

## 2. Data validation
- [x] Spot-check top-3 finishers (36 rows): trophies, UCL stage, clubs correct after fixing two bugs (trophy season after transfer; UCL stage label order)
- [x] Document coverage gaps — no national-team appearance data before 2025 (NT stats dropped); positions are TM current positions (minor drift, e.g. Neymar = Midfield); stats are attack-oriented (defenders/GKs disadvantaged)

## 3. Network analysis
- [x] Club concentration network — Real Madrid 30% + Barcelona 22% of all votes; top-5 clubs = 80%; each year's top-5 clubs take 85–98% (`scripts/04_networks.py`, figs 1–3)
- [x] Teammate network — 155 players, 307 edges; degree = `nominated_teammates` used in regression
- [x] Career-move network — 93 clubs; top bridges: Man United, Napoli, PSG, Liverpool, Man City, Chelsea (fig 4)

## 4. PCA + clustering
- [x] PCA on 10 individual stats — PC1 attacking output 46%, PC2 scorer vs creator 18%, PC3 minutes/UCL usage 17%
- [x] K-means on PC1–3; k=4 (silhouette flat 0.33 for k=2–4; k=4 most interpretable)
- [x] Labeled: Complete attackers / Pure scorers / Supporting attackers & mids / Defenders, keepers & deep mids — partly mirror position (stated as caveat)
- [x] Vote share by cluster — Complete attackers: 15% of nominees, 7 of 12 winners, avg 9.4% of votes (fig 5)

## 5. Regression
- [x] Models 1–4 (OLS, year FE, HC3 SEs) — R²: trophies 8%, stats 25%, both 36%, full 40% (figs 6–7)
- [x] Interaction position × UCL — UCL bonus +5.9 pts forwards (p=.04), +2.0 mids (ns), −1.0 defenders/GK (ns) (fig 8)
- [x] Robustness: excl. Messi & Ronaldo, log outcome, post-2022×UCL — stats, intl trophy, teammates hold; UCL main effect not robust; league title never matters

## 6. Deliverables
- [x] Figures (PNG, slide-ready) — `outputs/figures/fig1`–`fig8` (all visually checked; fixed label overlaps, truncated axis)
- [x] One-slide results table — robustness table in `outputs/PRESENTATION_SCRIPT.md`
- [x] Limitations slide content — slide 10 in script
- [x] 5–7 min speaker script split between two presenters — `outputs/PRESENTATION_SCRIPT.md` (10 slides + Q&A prep)
- [x] *(Optional)* Interactive network page — https://claude.ai/artifact/14BwhutqKsPGvXDZkG9L3S (private until shared); offline copy `outputs/interactive/ballon_dor_network.html`, built by `scripts/06_build_interactive.py`

## 6b. Follow-ups from review (2026-12-08, ~10:30 PM)
- [x] Explain club squares (intentional: no logos, trademark + CSP + size)
- [x] Define vote points on the page (1 pt = 1% of one year's votes, summed)
- [x] Career-move network: directed flows, destination/launchpad roles, busiest routes, how-to-read panel; new `fig4b_destinations_launchpads.png`; slide 4 rewritten

- [x] Interactive page: added **Player types** view (PCA map, color by type/position, type filters, search, stat arrows); slide 5 notes point to it

## 7. Remaining (team)
- [x] Build the deck — Slides artifact https://claude.ai/artifact/L2oYhkwgH3h9fWowxKLzce (11 slides incl. appendix, speaker notes on each); source copy in `outputs/slides/project/`
- [ ] Replace `[Presenter A] · [Presenter B]` on the cover with your names
- [ ] Rehearse once with a timer (target 6–7 min)

## Notes / decisions log
- Women's Ballon d'Or excluded (started 2018, too few years).
- Start at 2013 because free Transfermarkt stats are reliable from then.
- PCA is outside the course list; needs a one-sentence explanation in the talk.
- Regression outcome = vote share in percentage points; OLS + year fixed effects + HC3 robust SEs.
- k=4 clusters chosen for interpretability (silhouette flat for k=2–4).
