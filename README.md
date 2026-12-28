# Does kicking first win penalty shootouts?

FootballDream Research, published 26 December 2026; editorial explanation updated 28 December 2026. [Read the original study, interactive charts and tournament breakdowns](https://www.footballdream.in/research/penalty-shootout-first-kick).

![FootballDream headline chart showing 141 wins for first-kicking teams and 127 for second-kicking teams](charts/penalty-first-kick-study.png)

## Headline results

This descriptive study of men's international football shootouts examines actual kicking order, not the result of the first individual kick or the coin toss winner.

| Group | First team wins | Known order | Win rate | Wilson 95% interval |
|---|---:|---:|---:|---:|
| All matched competitions | 141 | 268 | 52.6% | 46.6–58.5% |
| FIFA World Cup finals tournament | 17 | 39 | 43.6% | 29.3–59.0% |
| 2020–2026 | 55 | 109 | 50.5% | 41.2–59.7% |
| Sensitivity: drawn individual match score only | 137 | 263 | 52.1% | 46.1–58.1% |

Of 734 original shootout records, 733 matched one result and 465 matched records had unknown order. We did not impute missing order. The known-order sample covers 20 June 1976 to 5 October 2026. The 95% interval includes 50%; these data do not establish a causal advantage. Coverage varies across competitions and eras, and the interval does not account for selection bias, repeated teams, differences in team quality or historical rule changes. Under [IFAB Law 10](https://www.theifab.com/laws/latest/determining-the-outcome-of-a-match/), the winner of the second coin toss chooses which team kicks first. The source is an independent archive, not an exhaustive official FIFA database.

## How to interpret these results

- **Modern sample:** 55 first-team wins and 54 second-team wins in the 109 known-order shootouts from 2020 to 2026. The interval includes an even split.
- **World Cup finals tournaments:** 17 first-team wins and 22 second-team wins among 39 recorded shootouts, across all stages. The 43.6% observation is not proof that going second is better. Recent World Cup shootouts may also be in the modern group, so these are overlapping descriptive views, not independent comparisons.
- **Coverage:** 56 of 279 matched pre-2000 records have known order (20.1%), versus 109 of 130 from 2020 to 2026 (83.8%). The denominator for the main rate is 268, not 733. The 465 missing orders remain unknown.
- **Sensitivity:** five known-order records were for matches where the individual score was not drawn, as can happen in a two-leg tie. Excluding them leaves 137/263 (52.1%; interval 46.1–58.1%). This alternative inclusion rule produces a similar result but does not resolve missingness or selection effects.

### The captain's decision and the limits of this archive

Under current IFAB Law 10, the referee normally determines the goal with a coin toss and the team that wins a separate second toss chooses whether to kick first. This dataset does not identify that toss winner, its choice, individual kick outcomes, score states, or taker and goalkeeper identifiers. Treat the reported rates as observations, not a decision rule or a causal estimate.

The [expanded article](https://www.footballdream.in/research/penalty-shootout-first-kick#decisions) offers a practical checklist for coaches, takers and goalkeepers to prepare for either order. Those suggestions have not been tested by this analysis. For follow-up research, a useful additional recording schema would contain the toss winner, chosen and actual order, individual outcomes, identities, score states, venue and competition.

**Revision note (28 December 2026):** The editorial explanation has been expanded. The pinned inputs, calculation, aggregate CSV, chart and original headline result remain unchanged; the same checksums apply.

## Files

- [Aggregate CSV](data/penalty-shootout-first-kick.csv): 110 rows of results, sensitivity, competition groups, eras and individual tournaments.
- [Python script](penalty-shootout-method.py): the published Python 3 standard-library calculation.
- [Original chart](charts/penalty-first-kick-study.png): published headline chart, 1200 × 630.
- [Checksums](SHA256SUMS): exact snapshot fingerprints for the above files.

Only already-public aggregate data, script and chart are mirrored here; raw source records are not included.

## Reproduce

Python 3 and an internet connection are sufficient. The script downloads two exact upstream CSVs, verifies their SHA-256 digests before processing, and writes a JSON result plus the aggregate CSV.

```sh
python3 penalty-shootout-method.py --out-dir reproduced
cmp data/penalty-shootout-first-kick.csv reproduced/penalty-shootout-first-kick.csv
shasum -a 256 -c SHA256SUMS
```

For offline reproduction, download the two pinned source CSVs to a directory and add `--input-dir /path/to/csvs` to the Python command. The public snapshot was independently rerun against the checksum-verified source files, and the generated CSV matched the original download byte-for-byte.

### Source and attribution

Mart Jürisoo, [international_results archive, pinned revision ca84241bb3eed854a1956a2fab442fe4daad40dd](https://github.com/martj42/international_results/tree/ca84241bb3eed854a1956a2fab442fe4daad40dd); [upstream CC0 1.0 license](https://github.com/martj42/international_results/blob/ca84241bb3eed854a1956a2fab442fe4daad40dd/LICENSE).

| Pinned inputs | SHA-256 |
|---|---|
| [results.csv](https://github.com/martj42/international_results/blob/ca84241bb3eed854a1956a2fab442fe4daad40dd/results.csv) | c1773d3e75629ceaa8215f09173f00a9053c04ecfb6bd1beb0b76080b1528dfb |
| [shootouts.csv](https://github.com/martj42/international_results/blob/ca84241bb3eed854a1956a2fab442fe4daad40dd/shootouts.csv) | 15b2015cbdf8c4cb35f1a529e7769ee8ef2314ba575cb036512a3f49e993d23e |

The original study permits citation and reuse of the factual aggregates; please credit both the archive and FootballDream's analysis. The upstream archive is CC0; this does not automatically relicense FootballDream's original code, chart or text. No new license is granted for those materials by this mirror.

**Suggested citation:** FootballDream Research (2026), “Does kicking first win penalty shootouts?”, analysis of Mart Jürisoo's international results archive, revision ca84241bb3ee. https://www.footballdream.in/research/penalty-shootout-first-kick
