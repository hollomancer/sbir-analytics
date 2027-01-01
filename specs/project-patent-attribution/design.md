# Patent disclosures at the research project level — design

## Unit and sources

The unit is an agency-qualified project paired with a U.S. patent family.
Start with NIH. Use the [pinned SBIR reader](../../sbir_etl/extractors/sbir_award_export.py).
Retain each [source award key](../../sbir_etl/identity/sbir_awards.py) under `sbir-source-v2`.
Use [NIH ExPORTER](https://reporter.nih.gov/exporter/patents/download) patent rows to find candidates.
Record the raw project number and each patent number. Require a separate copy of the public patent disclosure.
A crosswalk row alone cannot verify a link. Record snapshot date, SHA-256, publication and family map version.

Use `canonicalize_nih_query_key` from the [NIH adapter](../../sbir_etl/enrichers/nih_reporter/keys.py) for formatting.
Parse bounded identifiers inside the funding statement. Preserve the full raw string before projecting to the project key.
For NIH retain activity, institute and six-digit serial including leading zeros. Keep award type, support year and suffix separately.
Check the activity against the SBIR phase and project record. Do not guess an omitted activity from the award table.
For other agencies require a documented project namespace and crosswalk. A contract number alone may identify a different unit.

## What the reviewers decide

Two reviewers inspect the funding statement independently without seeing retrieval scores.
Record document URL, document hash, text offsets, quoted identifier, funding context, reviewer decisions and reason.
Resolve disagreements by a third review. Keep unresolved cases visible. Assess each identifier separately.

| Disclosure for proposed project R44AB012345 | Result |
|---|---|
| Funding under R44 AB012345 | Verified project, support year unknown |
| Funding under 2R44AB012345-03 while the query award ends in -02 | Verified project, year differs |
| Funding under R43AB012345 only | Different activity, no Phase II verification |
| Funding under AB012345 only | Incomplete identifier, abstain |
| R44AB012345 appears only in a cited article | No supporting disclosure |
| Source unavailable or truncated | Unknown coverage |

Keep multiple named projects. Preserve each supporting publication and deduplicate only the project–family pair.
A positive on one publication does not establish disclosure by every family member.
Report disagreements between the crosswalk and the text. Quarantine incompatible agency or project identities.

## Held-out retrieval

Select FY2016–2020 SBIR Phase II projects by proposal award date, including direct Phase II.
Use the earliest eligible award's title and abstract. Break date ties by source key.
Never choose the award most similar to a known patent. Use U.S. publications within five years after that award.
Freeze the earliest eligible title and abstract per family, breaking ties by publication number.
Report verified families outside the window, unresolved family IDs and missing texts separately.

Target 500 distinct held-out projects with at least one in-window documented family.
Proposed allocations are DoD 200, NIH 125, DOE 75, NSF 50 and NASA 50.
Report the NIH slice alone until other agencies have reviewed rules. Preserve shortfalls without duplicating awards.
Separately sample up to 500 projects without known links for blinded discovery review.
Absence from a crosswalk does not establish a negative. Check a seeded sample outside that crosswalk for missed disclosures.

Freeze splits before tuning. Keep projects, firms and linked families in connected groups.
Exclude pilot and development groups from test. Remove calibration families from the common candidate corpus.
Audit overlap with public model training IDs. Label uncheckable overlap explicitly.
Remove award numbers, names and acknowledgments from both sides. Use identical candidates and deterministic family-ID tie breaks.
Compare PatentSim with dense BGE-M3. Include BM25 as a control. Record model revisions and preprocessing.
Stratify errors by activity, repeated funding, same-firm competitors and publication lag.

## Evaluation

Start from reviewed pairs before retrieval. Give missing retrievals zero credit.
Mean reciprocal rank at 20 (MRR@20) averages the inverse first documented rank, with zero after 20.
Report Hit@20 and Recall@100 against known families. Show candidate losses, distinct groups and eligible project counts.
Report verified hits per 20 separately from precision. Only report precision for fully judged lists.
Keep discovery results separate from the frozen evaluation.

Test the proposed +0.05 MRR@20 gain with 5,000 paired group bootstrap draws and seed 20270101.
Resample connected groups, weighting projects equally within each replicate.
Reject the gain if the upper 95% percentile limit is below +0.05.
Advance to replication only if the lower limit exceeds +0.05. Otherwise report uncertainty.
A restricted run cannot settle the full target. No retrieval score creates an attribution.

## Replay contract

Use the half-open fiscal interval from 2015-10-01 to 2020-10-01, excluding the end date.
Use the proposal award date as day zero. Exclude day zero and include the fifth anniversary.
Require coverage through that anniversary. Count censored queries separately.
Use seed 20270101 to sample without replacement within agencies. Freeze selection before model scoring.
Build disclosure labels from every eligible publication in a family. Use only the representative text for discovery.
Cluster linked queries together when a family appears under multiple awards.
Freeze the candidate manifest before scoring. Stop on a changed checksum or missing identity map.
Record checkpoint revisions, text fields, masks, truncation, pooling, seeds and software versions.
Keep ranks for every system, including empty lists. Do not drop failed queries silently.

Keep a project table, a disclosure ledger and a ranked family table.
Join on agency, project ID and family ID. Retain unmatched records with reason codes.
Report how many candidate links lose support when the activity code is required.
For example, R43AB012345 cannot verify R44AB012345 even when the serial and firm match.
