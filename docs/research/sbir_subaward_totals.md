# Federal subawards to SBIR/STTR awardees

**Epistemic tier: exploratory. Not citable.** This note records a first count. It
does not support a research question as answerable. See
[epistemic tiers](../steering/epistemic-tiers.md).

**Question.** Which SBIR/STTR awardees receive federal first-tier subawards, and
how many dollars are reported? This feeds the **DIB integration** entry in
[research-questions.md](../research-questions.md).

**What this is not.** It is not a share of firm revenue. Firm revenue is not
public, so the count cannot say how much of a firm's income comes from
subcontract work.

## Result (FY2025, all agencies)

| Bucket | Firms | Subaward facts | Net reported dollars |
|---|---:|---:|---:|
| Headline: identifier match, names agree | 1,905 | 11,753 | $7.91B |
| Identifier match, names disagree or name missing (not in headline) | 108 | 1,331 | $2.37B |
| Exact-name match only, no identifier (not in headline) | 136 | 1,160 | $0.68B |

Headline concentration: the top 10 firms hold 18.4% of the dollars. The top 1%
of firms hold 27.7%. The median firm received $594K.

Headline by instrument: contracts $7.27B (1,539 firms); assistance $0.64B (460
firms).

Headline by awarding agency of the prime award: DoD $5.81B (1,342 firms), GSA
$1.05B (243), NASA $0.33B (184), HHS $0.28B (187), DOE $0.22B (167). All other
agencies together: about $0.23B.

FY2021–FY2024 are not in this note yet. USAspending did not finish those bulk
files on the first request. The script takes several files at once and removes
duplicate facts across them.

## Method

1. Download USAspending subaward bulk files (`sub_award_types` procurement and
   grant, by action date).
2. Build the SBIR/STTR awardee registry from the SBIR.gov bulk award file.
3. Match subawardees to the registry by exact UEI, then exact DUNS. Reuse
   `sbir_etl.supply_chain.subaward_network` for matching and for removing
   superseded report versions.
4. Check each identifier match by name with `sbir_etl.identity`
   (`company_name_similarity`, token-set, `recipient-v1`, threshold 0.8).
5. Count only identifier matches whose names agree in the headline.

Code: [`scripts/data/sbir_subaward_totals.py`](../../scripts/data/sbir_subaward_totals.py).

## Inputs

| Input | Detail |
|---|---|
| SBIR.gov `award_data_no_abstract.csv` | 219,784 rows, pulled 2026-12-16, sha256 `75a191fe…4ded` |
| USAspending subawards FY2025 | action dates 2024-10-01 to 2025-09-30, 592,250 rows, pulled 2026-12-16, sha256 `cb570487c7211c2fc692c4a507dfa03cd464652bb193b4dad3de4ffa70612dda` |

Neither file is committed. Both are public. Neither source gives a versioned
download link, so a fresh pull can differ.

## Known limits

- **Reporting gaps.** Subawards come from SAM.gov/FSRS. They are first-tier
  only, reported by the prime, and subject to the FFATA reporting threshold.
  Many primes do not report. Absence is not evidence of no subcontract work.
  The headline is a floor on reported dollars, not an estimate of all
  subcontract dollars.
- **UEI back-fill and acquisitions.** SBIR.gov writes current UEIs onto old
  award rows. After an acquisition, the UEI belongs to the buyer. Without the
  name check, Smiths Detection matched to Cyrano Sciences ($862M) and Raytheon
  to Photon Research Associates ($558M). The name check moves these out of the
  headline.
- **The name check misses buyers that keep the old name.** Token-set scoring
  gives full agreement when every word of one name is inside the other. A
  subsidiary named for its buyer plus the original firm passes. Examples now in
  the headline: CACI Mastodon Design ($78.6M), CACI Azure Summit Technology
  ($12.7M), CPI Radant Technologies ($12.7M), Raytheon Applied Signal
  Technology ($2.5M), L3Harris Kigre ($1.6M). In FY2025, 56 headline name pairs
  are not exact after normalization ($455.6M); most are spelling variants. For
  these cases the headline is too high.
- **The name check also drops renamed firms.** The disagree bucket mixes
  acquirers with firms that changed their name. Examples: Globe Rubber Works
  to Globe Composite Solutions ($87M), Alpha Beta Technologies to ABT ($19M).
  For these firms the headline is too low. The disagree bucket needs a manual
  review before any part of it moves into the headline.
- **Firm size today is unknown.** A firm that won an SBIR award decades ago may
  no longer be small. The count does not test current size.
- **Net dollars.** Report amendments can be negative. FY2025 had 744 negative
  facts (−$214M) before the name check. Totals are net.
- **GSA.** GSA's $1.05B likely reflects assisted acquisitions that GSA awards
  for other agencies. This was not checked.

## Relation to earlier work

[sbir_dib_supply_network.md](sbir_dib_supply_network.md) reports $52.79B for DoD
contract subawards, FY2021–FY2025. That note marks the figure as pre-fix: its
de-version key included the amount. It also had no name check. Do not compare
it to this note.

## Reproduce

```bash
uv run python scripts/data/sbir_subaward_totals.py \
    --awards award_data_no_abstract.csv \
    --subawards subawards_fy2025.zip \
    --output-dir reports/sbir_subaward_totals
```
