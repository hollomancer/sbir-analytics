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
| Headline: identifier match, names agree or firm renamed | 3,744 | 58,136 | $31.72B–$37.99B |
| of which: renamed, no other parent reported | 20 | 340 | $0.58B |
| of which: renamed, a parent with a different name is reported | 11 | 305 | $0.41B |
| Identifier match, no name link (not in headline) | 181 | 5,990 | $21.88B |
| Exact-name match only, no identifier (not in headline) | 245 | 5,176 | $3.64B |
| Amount equals the subaward number (not in any bucket) | — | 11 | $6.32B |
| Amount larger than the prime award's total obligation (not in any bucket) | — | 245 | $0.64B net |

The headline gives two figures because primes report the amount two ways (see
"Running totals" below). $37.99B adds every row. $31.72B adds only the largest
row of each subaward. **This is not a guaranteed range.** Rows with errors
that the two rules below do not catch stay in, and the true total can fall
outside it. Tables below use the sum of all rows.

Before the renamed firms were added, the range was $30.79B–$36.99B. Before
the prime-obligation check, it was $30.76B–$36.74B. The check removed 206
headline rows: +$1.14B of positive rows and −$2.39B of negative rows. The largest was −$2,048,119,487 from Northrop Grumman to Control Vision
on a prime award with $283.8M obligated.

By fiscal year: FY2021 $8.51B (1,882 firms), FY2022 $6.42B (1,871), FY2023
$7.68B (2,004), FY2024 $7.44B (2,067), FY2025 $7.94B (1,918).

Concentration: the top 10 firms hold 14.7% of the dollars. The top 1% of firms
hold 32.1%. The median firm received $879K over five years.

By instrument: contracts $35.03B (2,815 firms); assistance $2.96B (1,292
firms).

By awarding agency of the prime award: DoD $28.00B (2,557 firms), GSA $3.19B
(539), NASA $2.13B (464), HHS $1.69B (508), DOE $1.44B (498). All other
agencies together: about $1.53B.

## Method

1. Download USAspending subaward bulk files (`sub_award_types` procurement and
   grant, by action date).
2. Build the SBIR/STTR awardee registry from the SBIR.gov bulk award file.
3. Match subawardees to the registry by exact UEI, then exact DUNS. Reuse
   `sbir_etl.supply_chain.subaward_network` for matching and for removing
   superseded report versions.
4. Check each identifier match by name with `sbir_etl.identity`
   (`company_name_similarity`, token-set, `recipient-v1`, threshold 0.8).
5. Sort identifier matches whose names disagree. Call the firm renamed when
   the two names share a distinctive word (not a word such as "Systems" or
   "Technologies"), or one name is the initials of the other. Two renames that
   share no word are listed by hand: Invincea Labs to Two Six Labs, and Cree
   Research to Wolfspeed. A renamed firm is "owned" when the subaward files
   most often give a parent company with a different name. Otherwise it is
   "no other parent reported"; for most of those firms the parent field is
   empty. Count identifier matches whose
   names agree, and renamed firms, in the headline.
6. Hold out any row whose amount equals the digits of its subaward number.
7. Look up each prime award's total obligation on USAspending
   (`/api/v2/awards/{id}/`, 18,069 prime awards, pulled 2026-12-18). Hold out
   any row whose absolute amount is larger than that obligation. A first-tier
   subaward is paid from the prime award, so a larger amount is likely an
   error. See "Prime-obligation check" for when it can be real.

Code: [`scripts/data/sbir_subaward_totals.py`](../../scripts/data/sbir_subaward_totals.py).

## Inputs

| Input | Detail |
|---|---|
| SBIR.gov `award_data_no_abstract.csv` | 219,784 rows, S3 version `d3yqIFLQi7Fmi2g2eqwRwK42h7RNaud0`, pulled 2026-12-16 and again 2026-12-17 (same sha256 `75a191fe…4ded`) |
| USAspending subawards | Ten half-year files by action date, 2020-10-01 to 2025-09-30, requested 2026-12-16 and 2026-12-17. The run's `summary.json` lists each file's sha256. |
| USAspending prime award records | `total_obligation` for 18,069 prime awards from `/api/v2/awards/{id}/`, pulled 2026-12-18. 18,067 returned a value; 17,926 are positive. |

None of these inputs is committed. All are public. No source gives a versioned
download link, so a fresh pull can differ. Prime obligations change as awards
are modified, so a rerun of the check can hold out different rows.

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
  Sciences ($0.92B before the prime-obligation check, which removed one
  $858M row). The name check moves these out of the headline.
- **The name check misses buyers that keep the old name.** Token-set scoring
  gives full agreement when every word of one name is inside the other. A
  subsidiary named for its buyer plus the original firm passes. Examples now in
  the headline (FY2021–FY2025): CACI Mastodon Design ($118.3M), CACI Azure
  Summit Technology ($48.8M), CPI Radant Technologies ($34.6M), Raytheon
  Applied Signal Technology ($5.2M), L3Harris Kigre ($1.6M). Over five years,
  129 name pairs that pass the check are not exact after normalization ($2.56B,
  6.7% of the headline). Most are spelling variants, but this is the size of the
  known risk. If only independent firms should count, the headline is too high
  for these acquired units. The same holds for the "owned" renamed firms
  below.
- **Renamed firms.** The name check drops firms that changed their name. The
  rename rule (Method step 5) puts 31 of them back, $0.99B net. The largest
  are Edgewater Technology Associates to Edgewater Federal Solutions
  ($429.9M), Globe Rubber Works to Globe Composite Solutions ($179.2M, parent
  ESCO Technologies), Invincea Labs to Two Six Labs ($85.4M), BlackHorse
  Solutions to BlackHorse, a Parsons LLC ($63.0M) and DCI Solutions to Defense
  Contracting Inc ($54.1M). Apart from the two hand-listed renames, none was
  checked against public record. The "owned" group, $0.41B, is mostly firms now held by a larger
  company. Some carry the buyer's name, like the acquired units above: L-3
  Communications Sonoma EO, CPI Malibu Division, CACI Geomatics and
  BlackHorse, a Parsons LLC (about $86M). They are in the headline because the
  acquired unit still does the work. A reader who wants only independent firms
  can subtract the whole group.
  The parent field comes from the prime's report and was not checked
  elsewhere. Some owned firms are owned by their own holding company (Two Six
  Labs Holdings), or the parent is the firm's own old name (Abt Associates,
  SAFI Biotherapeutics).
- **The rename rule misses renames that share no word.** These stay out of the
  headline. The largest possible case is Millennium Engineering and
  Integration to Axient ($179.7M), which looks like a rebrand but was not
  verified. The rule can also link a buyer that shares one word with the firm
  it bought, or two firms with the same initials. Some small links may be
  chance: Lone Star Analysis to Lone Star Aerospace ($1.5M), and initials
  matches such as Advanced Solutions Inc to ASI Aerospace ($0.3M). The rule
  can also link two different firms that share a word that is common but not
  on the generic list, such as Physical Optics and Physical Sciences. Every
  link also needs a shared UEI or DUNS, which limits this. The 181 firms left out ($21.88B) are almost all buyers: Raytheon
  for Photon Research Associates ($10.40B), BAE Systems for OASYS Technology
  ($7.52B) and ALPHATECH ($0.05B), General Dynamics Mission Systems for
  Digital System Resources and Progeny Systems ($0.90B), Kratos for RT Logic
  ($0.54B), CGI Federal for Morgan Research ($0.22B). SBIR.gov keeps only one
  name per identifier, so its award history cannot separate renames from
  buyers.
- **Firm size today is unknown.** A firm that won an SBIR award decades ago may
  no longer be small. The count does not test current size.
- **Running totals.** Primes report some subawards as a running total and
  others as an increment, and no field says which. One SEAKR Engineering
  subaward from Lockheed Martin has rows of $59M, $74M, $74M, $82M, $85M, $85M,
  $86M and $86M, then later rows of $0.1M to $4M. Adding all rows counts the
  running total many times. Of 41,566 headline subaward numbers, 5,286 have
  more than one row. One subaward can also appear under several spellings of
  its number (`5300033936` and `5300033936 CO8`; zero padding). Each spelling
  keeps its own largest row, so the $31.72B figure is too high for those
  subawards. Two ways to normalize the number lower it. Using the first run of
  digits, without leading zeros, gives $30.40B (numbers with no such run share
  one group per firm and prime award). Using that run only when it
  has six or more digits gives $31.23B. Both also merge some different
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
  Other entry errors stay in unless the prime-obligation check catches them.
  `summary.json` lists the 15 largest and 15 smallest headline rows for
  review. The 30 rows of the earlier run were checked by hand; see "Manual
  check of 30 rows" below.
- **Prime-obligation check.** It removes rows that are larger than the prime
  award's obligation. A row under the prime's obligation can still be wrong.
  The check can also remove a real row: a prime can report a subcontract's full
  value, including options the government has not yet funded. Of the 206
  headline rows removed, 81 are at most 1.5 times the prime's obligation (net
  −$0.10B). Some of those may be real. A subaward under an indefinite-delivery
  contract can be reported against one task order. The check then compares it
  with that order's obligation only. The check also uses today's total
  obligation, not the total on the action date. In all buckets, 288 rows have
  no positive prime obligation on record and are not tested; 226 of them are
  headline rows (net $0.20B). USAspending supplies both the
  subaward rows and the prime records, so they are not independent sources.
- **Net dollars.** Report amendments can be negative. Identifier matches have
  2,369 negative rows (−$0.86B) before the name check. The headline has 1,818
  negative rows (−$0.30B). Totals are net.
- **GSA.** GSA's $3.19B likely reflects assisted acquisitions that GSA awards
  for other agencies. This was not checked.

## Manual check of 30 rows

On 2026-12-18 the 15 largest and 15 smallest headline rows of the earlier run
were compared with their prime award records on USAspending and with the
other rows of the same subaward. The prime-obligation check now removes the
five rows marked "Exceeds prime". Three of them (Veth, Rincon, Innoflight) are
task orders under indefinite-delivery contracts, so the subaward may cover more
than the one order. Dollars are millions.

| Firm | Prime | Amount | Prime obligation | Verdict | Reason |
|---|---|---:|---:|---|---|
| Technovare Systems | Northrop Grumman | 927.05 | 3,491.8 | Unresolved | Firm's other rows on this prime are $0.66M and −$0.14M |
| Veth Research Associates | Alion (now HII) | 325.78 | 32.4 | Exceeds prime | Ten times the prime's obligation |
| Strategic Technology Consulting | General Dynamics Land Systems | 201.51 | 1,213.3 | Unresolved | Firm's other row on this prime is $4.39M |
| Paragon Space Development | Northrop Grumman | 180.74 | 1,795.0 | Running total likely | Same subaward reported $116.20M in 2021 |
| Canvas II | CQ JV | 165.24 | 238.6 | Plausible | |
| The Kenific Group | Maximus Federal Services | 139.87 | 3,314.9 | Plausible | |
| Nammo Defense Systems | General Dynamics OTS | 132.28 | 219.7 | Plausible | Firm is now a large company |
| TechSource | Triad National Security | 125.00 | 36,360.3 | Plausible | 91 rows on this prime |
| Paragon Space Development | Northrop Grumman | 116.20 | 1,795.0 | Plausible | First row of the subaward |
| Astrion Group | Amentum Technology | 114.99 | 1,280.6 | Plausible | |
| Rincon Research | L-3 (now L3Harris) | 112.80 | 37.4 | Exceeds prime | Three times the prime's obligation |
| Ginkgo Bioworks | Missouri Dept. of Health | 88.00 | 668.7 | Plausible | |
| SEAKR Engineering | Lockheed Martin | 85.99 | 7,479.8 | Running total | Subaward reported $59.30M to $85.99M eight times |
| SEAKR Engineering | Lockheed Martin | 85.59 | 7,479.8 | Running total | Same subaward |
| SEAKR Engineering | Lockheed Martin | 85.10 | 7,479.8 | Running total | Same subaward |
| Control Vision | Northrop Grumman | −2,048.12 | 283.8 | Exceeds prime | Seven times the prime's obligation |
| Watring Technologies | Northrop Grumman | −300.25 | 283.8 | Exceeds prime | Larger than the obligation; earlier rows total $14.65M |
| Innoflight | Northrop Grumman | −39.65 | 0.2 | Exceeds prime | Prime obligated $0.2M |
| Orbis Sibro | Electric Boat | −37.42 | 1,360.3 | Unresolved | No earlier positive row in FY2021–FY2025 |
| Foster-Miller | General Atomics | −30.79 | 762.9 | Plausible correction | Subaward reported $36.49M five times |
| Paragon Space Development | Northrop Grumman | −18.30 | 1,795.0 | Plausible correction | Subaward has $135M of earlier rows |
| Foster-Miller | General Atomics | −12.26 | 762.9 | Plausible correction | Subaward reported $14.61M five times |
| Control Vision | Northrop Grumman | −11.40 | 1,526.5 | Unresolved | Earlier row on this subaward is $0.77M |
| Sierra Nevada | Lockheed Martin | −10.51 | 51.5 | Plausible correction | Subaward reported about $17M–$19M repeatedly |
| Cepeda Associates | Electric Boat | −6.58 | 32,165.9 | Plausible correction | Subaward reported $16.30M earlier |
| Systima Technologies | Lockheed Martin | −6.03 | 5,478.2 | Plausible correction | Subaward reported $20.64M earlier |
| Spotlight Therapeutics | University of Wisconsin | −4.14 | 27.0 | Plausible correction | Subaward reported $5.38M earlier |
| Scot Forge | Electric Boat | −3.98 | 35,752.9 | Plausible correction | Same subaward later +$6.68M and −$1.35M |
| Marotta Controls | Alliant Techsystems | −3.76 | 149.1 | Plausible correction | Subaward reported $4.13M twice |
| Marotta Controls | Alliant Techsystems | −3.76 | 149.1 | Plausible correction | Same subaward |

"Plausible" means the row fits under its prime award and looks normal next to
the subaward's other rows. It does not mean the row was confirmed. If the two
unresolved positive rows (Technovare, Strategic Technology Consulting) are
also wrong, the headline falls by $1.13B at both ends.

## Relation to earlier work

[sbir_dib_supply_network.md](sbir_dib_supply_network.md) reports $52.79B for DoD
contract subawards, FY2021–FY2025. That note marks the figure as pre-fix: its
de-version key included the amount. It also had no name check and no
entry-error rule. Do not compare it to this note. PR #906 first reported
FY2025 alone as $7.91B, PR #907 reported $29.79B–$35.72B for five years, and
PR #908 reported $30.79B–$36.99B before renamed firms were added. This note
replaces all three figures.

## Reproduce

```bash
uv run python scripts/data/sbir_subaward_totals.py \
    --awards award_data_no_abstract.csv \
    --subawards subawards_fy2021a.zip ... subawards_fy2025b.zip \
    --output-dir reports/sbir_subaward_totals \
    --prime-cache prime_award_cache
```
