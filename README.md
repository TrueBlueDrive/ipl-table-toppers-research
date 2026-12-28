# How often do IPL table toppers win the title?

CricketDream Editorial Team — 28 December 2026, version 1.

[Original research, interactive charts and the full methodology](https://www.cricketdream.in/research/ipl-table-toppers) · [CricketDream Research Hub](https://www.cricketdream.in/research)

## Findings

The IPL introduced the Qualifier 1/Qualifier 2 playoff route in 2011. This study follows every regular-season table leader through all 16 completed seasons of that format, 2011–2026.

| Outcome | Seasons |
|---|---:|
| League leader won title | 6 of 16 |
| League leader lost final | 7 of 16 |
| League leader lost Qualifier 2 | 3 of 16 |
| Table leader won title after winning Qualifier 1 | 5 of 6 |
| Table leader won title after losing Qualifier 1 | 1 of 10 |
| Final repeated Qualifier 1 pairing | 13 of 16 |
| Qualifier 1 loser reversed outcome in rematch | 2 of 13 |

Mumbai in 2017 was the only first-place team to lose Qualifier 1 and subsequently win the trophy. Hyderabad's 2016 championship came through the Eliminator, not a Qualifier 1 loss. The study describes historical results; it is not a forecast, betting model or causal analysis.

## Files

- [seasons.csv](seasons.csv) — exact published 16-season dataset.
- [reproduce.py](reproduce.py) — exact published standard-library Python reproduction.
- [README.txt](README.txt) — original methodology, attribution, coverage, source SHA-256, field notes and scorecard references.
- [CHECKSUMS.txt](CHECKSUMS.txt) — original published checksums.

Raw match archives and protected graphics are **not** redistributed here.

## Reproduce the research

Requires Python 3.9+ and the publicly downloadable IPL JSON archive from [Cricsheet](https://cricsheet.org/downloads/). Download [ipl_json.zip](https://cricsheet.org/downloads/ipl_json.zip), then run:

```sh
shasum -a 256 -c CHECKSUMS.txt
python3 reproduce.py ipl_json.zip > check.csv
diff -u seasons.csv check.csv
```

The original archived ZIP checksum is `841b98290a08bdf2a063a9f4d6342fb2363ff246491ed3db4c571bddb6ea2a79`. The upstream archive URL can change over time. On independent verification of this mirror, the currently served ZIP had SHA-256 `46ff2f5e41147510a55502e52ea8761b216a319974cad907d6ff2d8c2d4be495`. The original script reported that difference, read 1,068 playoff-era matches, and reproduced all 16 published season rows byte-for-byte. This is a confirmed result reproduction with a newer or differently packaged archive, not a claim to have retrieved the original archive bytes. Future archive versions should be checked before citation.

The league leader is taken from published end-of-league ranks, not inferred from team order or points alone. Nine absent zero-delivery league fixtures are reconciled using one point per side; no winners are inferred. The original notes document the interrupted 2025 fixture and replacement. This census does not isolate effects of rest, venue, home advantage, form, team strength or repeated franchise participation.

## Source and license

Contains information from [Cricsheet](https://cricsheet.org/downloads/), made available under its [Open Data Commons Attribution License 1.0](https://opendatacommons.org/licenses/by/1-0/); see [Cricsheet licensing](https://cricsheet.org/licensing/). The derived season dataset is offered under the same ODC-BY 1.0 license, as specified in the unchanged original README. Please retain both the source and CricketDream attribution. No new license is granted for original code, prose, or artwork by this mirror.

This research is independent of the cricket league. Historical team and competition names are used solely to identify results. No league or club endorsement is claimed.

**Suggested citation:** CricketDream Editorial Team (2026), “How often do IPL table toppers win the title?”, analysis of Cricsheet match records and historical IPL league standings, v1, through 31 May 2026. https://www.cricketdream.in/research/ipl-table-toppers

Related study: [The strongest IPL teams ever](https://www.cricketdream.in/blog/strongest-ipl-teams-ever-14-0) and its [reproduction repository](https://github.com/TrueBlueDrive/ipl-team-strength-research).
