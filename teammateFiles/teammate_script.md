# European soccer network: summary for a teammate

## What this is
We mapped how European soccer clubs and players are connected. Two clubs are linked when players
who each played at least 900 league minutes at both clubs. Thicker lines mean more league minutes.
This is a network graph, not a neural network: nothing is trained or predicted.

**Data:** Transfermarkt data via the dcaribou/transfermarkt-datasets project (CC0, public domain).
League matches only, 2021/22 to 2025/26, covering the Premier League, La Liga, Serie A, Bundesliga
and Ligue 1. Snapshot current to July 2026, downloaded 2 December 2026.

## The five findings

1. **Clubs mostly share players within their own league.**
   55.6% of shared-player links join two clubs in the same league, although only 19.4% of all
   possible club pairs are in the same league. Loans are included.

2. **Goalkeepers have the longest ties.**
   Six of the top ten longest player-club ties are goalkeepers. David Soria has 17,089 of a possible
   17,100 minutes at one club. The window starts in 2021.

3. **Aston Villa has the most of the 100 strongest ties.**
   Villa has 5. The next clubs (Napoli, Arsenal, Mallorca, Osasuna and Rayo Vallecano) have 4 each.
   The margin is narrow.

4. **Rennes is the biggest bridge between clubs.**
   Rennes ranks first or second on how often it sits on the shortest routes between other clubs,
   at every cut-off we tested (450, 900 and 1,800 minutes, weighted or not). The data doesn't show why.

5. **Premier League squads change least from season to season.**
   76% of Premier League minutes went to players who also played for the club the season before,
   against 64% in Ligue 1. This covers 2022/23 to 2025/26 and excludes clubs that were not in the
   same top flight the season before. It describes the pattern and doesn't explain it.

## What the data does not show
- Why any club sits where it does. The graph shows connections, not causes.
- Moves to or from clubs outside these five leagues.
- Whether loans should count the same as permanent moves. We included them.
- Minutes have not been checked against an outside source. Appearance totals for several goalkeepers
  and defenders were checked against Wikipedia and match.

## Files and links
- **Presentation:** Canva design "European Soccer Connections" (edit link: https://www.canva.com/d/G6N-jpv9XFLAcmm).
- **Interactive graph:** https://claude.ai/artifact/K2k4dHboSGusuGYax9c6j4 (private; access must be granted by the owner).
- **Interactive graph, offline copy:** share/soccer_network.html in the project folder. It is one self-contained file
  that opens in any browser.

## Suggested way to walk through it (about 5 minutes)
Open with the question: who is connected to whom in European soccer? Show the club graph (slide 4) and
explain the two numbers. Then the goalkeeper and Villa results, then Rennes (slide 8) using the interactive page.
Close with the Premier League turnover (slide 9), then ask for questions.
