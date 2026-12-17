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

## Result (FY2021–FY2025, all agencies)

| Bucket | Firms | Subaward facts | Net reported dollars |
|---|---:|---:|---:|
| Headline: identifier match, names agree | 3,725 | 57,692 | $29.79B–$35.72B |
| Identifier match, names disagree or name missing (not in headline) | 212 | 6,649 | $23.77B |
| Exact-name match only, no identifier (not in headline) | 246 | 5,206 | $4.66B |
| Amount equals the subaward number (not in any bucket) | — | 11 | $6.32B |

The headline gives two figures because primes report the amount two ways (see
"Running totals" below). $35.72B adds every row. $29.79B adds only the largest
row of each subaward. **This is not a guaranteed range.** Both figures still
include a −$2.05B row that is likely an entry error (see "Entry errors"),
and the true total can fall outside them. Tables below use the sum of all rows.

By fiscal year: FY2021 $8.71B (1,870 firms), FY2022 $6.03B (1,864), FY2023
$7.34B (1,995), FY2024 $5.71B (2,050), FY2025 $7.92B (1,905). FY2024 includes
the −$2.05B Control Vision row; without it, FY2024 is about $7.76B. The FY2024
dip comes from this row.

Concentration: the top 10 firms hold 15.6% of the dollars. The top 1% of firms
hold 34.2%. The median firm received $886K over five years.

By instrument: contracts $32.76B (2,796 firms); assistance $2.96B (1,292
firms).

By awarding agency of the prime award: DoD $26.10B (2,535 firms), GSA $3.21B
(538), NASA $2.13B (458), HHS $1.70B (506), DOE $1.01B (497). All other
agencies together: about $1.56B.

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
6. Hold out any row whose amount equals the digits of its subaward number.

Code: [`scripts/data/sbir_subaward_totals.py`](../../scripts/data/sbir_subaward_totals.py).

## Inputs

| Input | Detail |
|---|---|
| SBIR.gov `award_data_no_abstract.csv` | 219,784 rows, S3 version `d3yqIFLQi7Fmi2g2eqwRwK42h7RNaud0`, pulled 2026-12-16 and again 2026-12-17 (same sha256 `75a191fe…4ded`) |
| USAspending subawards | Ten half-year files by action date, 2020-10-01 to 2025-09-30, requested 2026-12-16 and 2026-12-17. The run's `summary.json` lists each file's sha256. |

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
  name check, Raytheon matched to Photon Research Associates ($10.40B),
  BAE Systems to OASYS Technology ($7.52B) and Smiths Detection to Cyrano
  Sciences ($0.92B). The name check moves these out of the
  headline.
- **The name check misses buyers that keep the old name.** Token-set scoring
  gives full agreement when every word of one name is inside the other. A
  subsidiary named for its buyer plus the original firm passes. Examples now in
  the headline (FY2021–FY2025): CACI Mastodon Design ($118.6M), CACI Azure
  Summit Technology ($57.4M), CPI Radant Technologies ($34.7M), Raytheon
  Applied Signal Technology ($5.2M), L3Harris Kigre ($1.6M). Over five years,
  129 headline name pairs are not exact after normalization ($2.64B, 7.4% of
  the headline). Most are spelling variants, but this is the size of the
  known risk. For the acquired firms the headline is too high.
- **The name check also drops renamed firms.** The disagree bucket mixes
  acquirers with firms that changed their name. Examples (FY2021–FY2025):
  Globe Rubber Works to Globe Composite Solutions ($179.2M), Alpha Beta
  Technologies to ABT ($26.9M).
  For these firms the headline is too low. The disagree bucket needs a manual
  review before any part of it moves into the headline.
- **Firm size today is unknown.** A firm that won an SBIR award decades ago may
  no longer be small. The count does not test current size.
- **Running totals.** Primes report some subawards as a running total and
  others as an increment, and no field says which. One SEAKR Engineering
  subaward from Lockheed Martin has rows of $59M, $74M, $74M, $82M, $85M, $85M,
  $86M and $86M, then later rows of $0.1M to $4M. Adding all rows counts the
  running total many times. Of 41,317 headline subaward numbers, 5,239 have
  more than one row. One subaward can also appear under several spellings of
  its number (`5300033936` and `5300033936 CO8`; zero padding). Each spelling
  keeps its own largest row, so the $29.79B figure is too high for those
  subawards. Two ways to normalize the number lower it. Using the first run of
  digits, without leading zeros, gives $28.50B (numbers with no such run share
  one group per firm and prime award). Using that run only when it
  has six or more digits gives $29.33B. Both also merge some different
  subawards (`10P0090591` and `10P0091409`), so
  the script keeps the raw number.
- **Entry errors.** Some primes typed the subaward number into the amount
  field. Northrop Grumman reported $5,300,094,091 to OPTX Imaging Systems
  (subaward number 5300094091) and $1,012,289,627 to Quallion (1012289627).
  The script holds out rows whose amount equals the digits of the subaward
  number: 11 rows, $6.32B. For a held-out row, the mistake can also go the
  other way: the amount was typed into the number field, and the amount is
  right. Apart from the two Northrop rows, the held-out rows total
  $5.06M, of which $0.76M would be in the headline. Numbers with a decimal point are not caught
  (5 headline rows, $2.03M).
  Other likely entry errors stay in. The largest is −$2,048,119,487 from
  Northrop Grumman to Control Vision (2024-04-10, prime award HQ014716C0035);
  that firm's other positive rows are $0.4M–$3.9M, and it has one other
  negative row (−$11.4M). The same prime award also reports
  −$300M to Watring Technologies (2023-04-17). `summary.json` lists the 15
  largest and 15 smallest headline rows for review. The largest is $927M from
  Northrop Grumman to Technovare Systems. None of these rows was checked.
- **Net dollars.** Report amendments can be negative. Identifier matches had
  2,372 negative rows (−$3.25B) before the name check. The headline has 1,814
  negative rows (−$2.68B), of which −$2.12B is in FY2024. Totals are net.
- **GSA.** GSA's $3.21B likely reflects assisted acquisitions that GSA awards
  for other agencies. This was not checked.

## Relation to earlier work

[sbir_dib_supply_network.md](sbir_dib_supply_network.md) reports $52.79B for DoD
contract subawards, FY2021–FY2025. That note marks the figure as pre-fix: its
de-version key included the amount. It also had no name check and no
entry-error rule. Do not compare it to this note. PR #906 first reported
FY2025 alone as $7.91B; this note replaces that figure.

## Reproduce

```bash
uv run python scripts/data/sbir_subaward_totals.py \
    --awards award_data_no_abstract.csv \
    --subawards subawards_fy2021a.zip ... subawards_fy2025b.zip \
    --output-dir reports/sbir_subaward_totals
```
