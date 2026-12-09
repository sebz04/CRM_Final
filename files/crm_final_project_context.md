# CRM Final Project Context for AI Assistance

## Purpose of this file

This file gives an AI research assistant the context needed to help develop, evaluate, and improve a final project for a Customer Relationship Management (CRM) class. The assistant should act as an experienced researcher and data analyst who understands CRM, social/network analysis, research design, data validity, and communicating insights to an audience.

The assistant should not simply approve the existing idea. It should critically assess whether the research question, data, methods, visualizations, and implications are strong enough for the assignment, while preserving the team’s work where it is useful.

## Assignment context

The final project requires the team to:

1. Identify and frame a meaningful research question.
2. Explain why the question is interesting, important, or practically valuable.
3. Find or construct data that can answer the question.
4. Create any useful derived variables or new constructs from the raw data.
5. Evaluate whether the data validly represents the question.
6. Choose an appropriate analytical method and explain why it fits.
7. Present insights, limitations, and implications: what should someone know or do differently after seeing the study?
8. Communicate the results clearly to the intended audience.

The professor emphasized that a good project should ask a question the team does not already know the answer to, use data that represents the question well, select a method that fits the question and data, and tell a valuable story. Methodological complexity is not automatically a virtue.

## Analytical tools learned in the course

The team has learned and may use:

- Linear regression
- Clustering
- Interaction analysis
- Network analysis
- Natural language processing (NLP)

The assistant should recommend methods based on the research question and data—not force every method into the project. It should also suggest combinations of methods when they produce genuinely stronger insight.

## Original project idea

The team originally proposed a network-analysis project involving Ballon d’Or winners. The rough idea was to collect information about the winners, represent meaningful relationships among players, clubs, countries, teams, or other entities as a network, and publish an interactive or otherwise shareable analysis that allows others to explore the findings.

The user feels the project could support more analysis than a single network chart. The assistant should therefore propose additional analytics ideas, such as regression, clustering, interaction analysis, or NLP, only when they strengthen the central research story.

Potential directions to investigate include:

- Whether Ballon d’Or winners form identifiable career, club, country, league, or teammate communities.
- Whether network position is associated with recognition, longevity, awards, or career outcomes.
- Whether relationships differ by era, position, gender, nationality, league, or award period.
- Whether the network reveals concentration of influence among certain clubs, leagues, countries, agents, teammates, or generations.
- Whether clusters or communities correspond to recognizable soccer eras or career pathways.
- Whether textual descriptions, biographies, voting summaries, or news coverage reveal themes that complement the network findings.

These are possibilities, not established conclusions. The assistant should first check data availability, definitions, sample size, and validity.

## Teammate’s current project: European soccer network

The teammate began a presentation titled **European Soccer Connections**. It analyzes players and clubs from the top five European leagues:

- Premier League
- La Liga
- Serie A
- Bundesliga
- Ligue 1

The current study covers league seasons from 2021/22 through 2025/26. The stated data source is Transfermarkt match-record data accessed through the public `dcaribou/transfermarkt-datasets` project. The presentation says the snapshot was downloaded on December 2, 2026, and was current through July 2026.

The main network definition is:

- Nodes can represent clubs or players.
- Two clubs are connected when players played at least 900 league minutes at both clubs during the study window.
- In the club-to-club view, thicker lines represent stronger relationships based on shared player minutes.
- Loans are included and are treated like other player-club relationships.

The presentation reports:

- 5 leagues
- 130 clubs
- 5,526 players
- 8,085 player-club relationships/connections, as labeled in the presentation

### Current reported findings

1. **Shared players are mostly within the same league.**
   Approximately 55.6% (rounded to 56% in the slides) of shared-player links connect clubs within the same league, even though same-league pairs represent only 19.4% of all possible club pairs.

2. **Goalkeepers have many of the longest player-club ties.**
   Six of the ten longest ties are reported to involve goalkeepers. David Soria is reported as having 17,089 of a possible 17,100 league minutes at Getafe during the window.

3. **Aston Villa appears most often among the 100 strongest ties.**
   Aston Villa appears five times; Napoli, Arsenal, Mallorca, Osasuna, and Rayo Vallecano appear four times each. The difference is narrow and should not be overstated.

4. **Rennes is reported as a major bridge between clubs.**
   Rennes ranks first or second on betweenness-style bridge measures across multiple cutoffs and weighted/unweighted specifications. The presentation reports that 42 of 54 Rennes regulars also played at least 900 minutes for another club, and that those clubs span all five leagues.

5. **Premier League squads show the highest season-to-season continuity.**
   The presentation reports that 76% of Premier League minutes went to players who also played for the same club in the previous season, compared with 64% in Ligue 1. The result is descriptive and does not establish why the difference exists.

### Important limitations already acknowledged

The existing presentation notes that:

- It includes league matches only, not cups, European competition, or international matches.
- The five-season window cuts off earlier and later parts of players’ careers.
- Transfers involving clubs outside the five leagues are invisible.
- Loans are treated the same as permanent transfers.
- Seasons and club histories are not perfectly comparable because of promotion, relegation, and differing numbers of top-flight seasons.
- Some match/player records may be incomplete.
- The analysis shows connections and patterns, not causal explanations.
- Minutes have not been fully validated against an external authoritative source.

## Materials supplied as further context

The project materials include:

1. **Research Design presentation from the professor**
   - Explains how to develop a context, question, data plan, construct validity, method, and implications.
   - Uses a location-synergy project as an example.
   - Emphasizes the sequence: question, data, new constructs, validity, method, implications, and value.

2. **European Soccer Connections presentation/PDF**
   - Contains the teammate’s current slides, visualizations, findings, and limitations.

3. **Teammate script/AI exchange notes**
   - Describes the network construction, data source, findings, suggested presentation flow, and links to an interactive graph.

The assistant should treat the presentation and script as the team’s current working analysis, not as independently verified facts. Claims should be checked against the underlying data and code before being presented as final.

## What the assistant should help with

The assistant should help the team decide whether the current project is sufficient and how to make it stronger. Specifically, it should:

- Evaluate whether the research question is explicit, specific, interesting, and answerable.
- Explain whether the current European soccer network is genuinely a CRM-relevant project or needs a clearer relationship-management framing.
- Identify gaps between the professor’s research-design requirements and the current presentation.
- Critique the network definitions, thresholds, weighting choices, and interpretation of centrality.
- Check whether the reported numbers are internally consistent and whether they need external validation.
- Recommend a focused primary research question and several optional subquestions.
- Suggest additional analyses that are feasible with the available data.
- Distinguish essential improvements from optional enhancements.
- Help design clear charts, tables, dashboards, or an interactive publication.
- Help write the final presentation narrative, methodology explanation, limitations, and implications.
- Avoid overclaiming causality from descriptive network patterns.

## Possible additional analyses to consider

These should be evaluated for feasibility and relevance rather than added automatically.

### Network-analysis extensions

- Compare networks by season instead of pooling five seasons.
- Compare domestic versus cross-league connections.
- Use community detection to identify club ecosystems or player-mobility communities.
- Compare centrality measures and explain what each one means in soccer terms.
- Test sensitivity to the 450-, 900-, and 1,800-minute thresholds.
- Compare weighted and unweighted networks.
- Separate loans from permanent transfers if the data allows.
- Analyze how promotion/relegation affects network position.
- Identify players who function as bridges between leagues or club communities.
- Measure network changes over time rather than presenting only a static graph.

### Regression or interaction analysis

If appropriate player- or club-level outcomes are available, test whether network position, continuity, league, position, age, or club characteristics are associated with an outcome. Possible outcomes might include minutes, retention, transfers, awards, or club performance. The assistant must clearly state that association is not causation and identify confounders.

### Clustering

Cluster clubs or players using features such as league, shared-player ties, squad continuity, centrality, player positions, nationality, age, or transfer patterns. Then describe whether the clusters represent meaningful soccer pathways rather than arbitrary mathematical groupings.

### NLP

If reliable text data can be collected, analyze player biographies, award citations, news coverage, or club descriptions to identify recurring narratives around recognition, movement, leadership, rivalry, or career development. NLP should only be used if the text corpus is sufficiently consistent and the research question benefits from it.

### Ballon d’Or extension

The original Ballon d’Or concept could be retained as the central project or used as a comparison. Possible comparisons include award winners versus highly connected non-winners, network position before and after winning, club/league concentration among winners, or era-based changes in the award network. These ideas require careful definitions and complete data.

## Standards for the assistant’s recommendations

The assistant should:

- Take the role of an experienced CRM/data-analysis researcher.
- Be honest about whether the current work is strong enough.
- Ask for missing information when it materially affects the recommendation.
- Prefer one coherent research story over a collection of disconnected charts.
- Explain the practical or conceptual value of each proposed analysis.
- Separate evidence, assumptions, interpretation, and speculation.
- Prioritize reproducibility, transparent definitions, and sensitivity checks.
- Recommend a manageable scope for a final class project.
- Flag any issue that could undermine grading, such as weak question framing, unclear CRM relevance, unsupported numbers, or methods that are too complex to explain.

## Desired first response from a future AI agent

Begin by giving:

1. A candid assessment of whether the current European soccer network project is sufficient as presented.
2. The strongest version of the research question that the existing work could answer.
3. The three most valuable improvements or additional analyses, ranked by priority and feasibility.
4. Any critical questions or missing files/data needed before making a final recommendation.

Do not begin by generating a large number of disconnected project ideas. First diagnose the current work, then propose a focused path forward.
