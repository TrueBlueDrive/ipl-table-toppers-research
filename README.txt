CricketDream Editorial Team | IPL table toppers, 2011 to 2026 | 28 Dec 2026 | v1
https://www.cricketdream.in/research/ipl-table-toppers
Contains information from Cricsheet (https://cricsheet.org/downloads/), made
available under ODC-BY 1.0 https://opendatacommons.org/licenses/by/1-0/
Our derived season file is offered under the same licence. Retain attribution.
No original match files, venue feeds or protected graphics included.

Input: https://cricsheet.org/downloads/ipl_json.zip (JSON 1.2.0)
SHA-256 841b98290a08bdf2a063a9f4d6342fb2363ff246491ed3db4c571bddb6ea2a79
Snapshot checked 28 December 2026. Final included: 31 May 2026. Files may change.
Python 3.9 or newer, standard library, no accounts or third-party packages.
  python3 reproduce.py ipl_json.zip > check.csv
  diff -u seasons.csv check.csv
Output is UTF-8, comma-separated, one season per row. Order is chronological.
Never extract a team rank from the batting order or team order in the JSON.

1,243 files overall. Exclude 2008-10 (175 files, semi-finals). Read 1,068
files in the playoff era: 64 knockout/playoff games plus 1,004 regular files.
Skip interrupted PBKS v Delhi on 8 May 2025 (replacement played on 24 May).
That leaves 1,003 league files. Credit one shared point to each side for
each unrecorded abandoned fixture (9 fixtures: 1,2,1,1,3,1 in 2011, 2012,
2015, 2017, 2024, 2025). The round count is 16 league games per club in
2012 and 2013, otherwise 14. No imputed winners. Other no-results and
unresolved ties split points. A tie settled by a Super Over uses its winner.
Do not add Super Overs as extra games. No deliveries, roles or replacement
players enter the measure; rain-shortened results stand as awarded.

First = final published league rank, not a points-only sort. Manual season
key in LEADERS checked against https://www.iplt20.com/points-table (choose
season), https://iplscheduleupdates.com/points-table/ and playoff pairs.
Ties between the top two in 2013, 2018, 2019, 2025, 2026 use published rank,
not a reconstructed net run rate. Second = other Qualifier 1 side.
points_first and points_second are independently reconstructed points.
q1_win/q1_loss = first qualifier winner/loser. q2_win = second qualifier
winner. champion/runner_up = final winner/loser. leader_exit = first's last
result. rematch is 1 when Q1 loser wins Q2. reversal is 1 if Q1 loser wins
the title. Flags are zero otherwise. No model or forecast.
RCB Bangalore/Bengaluru, CSK Chennai, DD Delhi Daredevils, DC Delhi Capitals,
KKR Kolkata, MI Mumbai, KXIP Kings XI Punjab, PBKS Punjab Kings, GL Gujarat
Lions, GT Gujarat Titans, SRH Hyderabad, RR Rajasthan, RPS Rising Pune
Supergiant, LSG Lucknow. Team names are season-specific.
Scorecard cross-checks:
https://www.iplt20.com/news/article/report-qualifier-1-dd-v-kkr
https://www.iplt20.com/news/article/match-report-q1-mi-vs-rps
https://www.iplt20.com/news/article/tata-ipl-2025-final-rcb-vs-pbks-match-report
https://www.iplt20.com/news/article/tata-ipl-2026-qualifier-1-rcb-vs-gt-match-report


Hand audit and field notes
One year per row. Champions cross-checked against the existing 166-row title
register. Ordered the final four fixtures independently of the stage names.
2012: Delhi, 22 points, lost to Kolkata then Chennai. 2017: first-place
Mumbai lost to Pune, beat Kolkata, then 129/8 to 128/6 against Pune.
2025: Punjab 101 in Q1; RCB won the final by six runs. 2026: RCB beat
Gujarat in Q1 by 92 runs and in the final by five wickets.
Additional references:
https://www.iplt20.com/news/article/match-report-final-rps-vs-mi
https://www.iplt20.com/news/article/tata-ipl-2026-final-rcb-v-gt-match-report
https://www.iplt20.com/news/article/tata-ipl-2024-match-70-rr-vs-kkr-match-report
https://www.iplt20.com/news/article/tata-ipl-2025-qualifier-1-pbks-vs-rcb-match-report
Recalculate all headline totals using the CSV. Filter first = q1_loss, then
count q2_win = first for final entries and champion = first for title wins.
To test sensitivity restrict to points_first > points_second or first != MI.
Percentages in the article round to the nearest whole percentage point.
For a newer download compare the 16 rows against this release before citing.
This editorial analysis is independent of the league. League and club names
identify historical results only. No league or club endorsement is claimed.

Team form book on /research: Kings XI Punjab, 2014, and Kolkata, 2024.
League only, sorted by date. Results from the same Cricsheet archive.
Both Kolkata games without a delivery are appended (Gujarat, 13 May and
Rajasthan, 19 May). No inferred result. Reuse the CSV and season checks
with the attribution at the top of this file.


Audit trail before release: 1,003 included regular-season files plus nine
missing no-result fixtures = 1,012 scheduled league matches in 2011-26.
Reconciled 18 missing team appearances, not 18 different matches. Three of
the nine were in 2024. Kolkata was involved twice, Gujarat twice, Hyderabad
and Rajasthan once each. The two additional Kolkata fixtures in the form
book are part of those three. They change points but never create a winner.
No playoff records were missing. For all 19 seasons we also compared all
166 franchise W/L pairs against a separate historical standings archive.
Recheck in the source checkout with scripts/research/audit-standings.py,
passing saved points-table HTML followed by the unzipped match directory.


2026-12-28 pre-release audit: corrected the written coverage note from eight
to nine absent fixtures. The reconstruction already allocated all 18 team
appearances, including six in 2024. No season record or champion changed.
The external audit reads HTML saved from the secondary standings URL in this
file. Season pages can change, so record download dates. The audit covers
142 records in 2011-26 and an extra 24 W/L pairs from the earlier model.
Club wins, losses and season flags are observed. The XI ratings in the
separate companion are model outputs. Do not use them as win probabilities.
