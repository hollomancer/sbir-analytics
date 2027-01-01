# Patent attribution to a specific SBIR award — design

## Two distinct decisions

1. **Discovery.** Can masked award text retrieve a family containing a disclosure of that precise award?
2. **Verification.** Can an analyst identify the specific award from the disclosure without reading a similarity score?

Keep the evaluation labels independent of both decisions. Run verification on the full reviewed sample, including retrieval misses.
A high rank never overrides the verification rule. Neither decision requires another C2 spec to merge.

## Resolve an identifier

Pin the public patent texts, family map and [verified award export](../../sbir_etl/extractors/sbir_award_export.py).
Store file hashes, source dates, disclosure URL, publication number, statement offsets and raw identifier.
Retain the raw agency, branch, program, phase, tracking number, Contract and proposal award date.
Use [sbir-source-v2](../../sbir_etl/identity/sbir_awards.py) to track source awards. Keep source edition and row position.
A generated key cannot replace a missing identifier in the statement.

Begin with NIH. Apply [structured query formatting](../../sbir_etl/enrichers/nih_reporter/keys.py) to individual bounded tokens.
Retain application type, activity, institute, serial, support year and every suffix character.
Compare the complete token with the award's Contract field in the same agency namespace.
Preserve punctuation, leading zeros and suffix order. Never infer a year from the grant date.
Require an agency-specific documented rule before adding other identifier formats.
If a format identifies only a parent agreement, abstain from assigning an underlying action.

Resolve against all available years, phases and programs before selecting test awards.
Collapse identical repeated records only with matching keys and verified equivalent source fields.
Retain the source rows. Quarantine conflicting editions and multiple distinct matches.
Do not break ties by firm name, chronology, dollar value or semantic score.

| Input for target 2R44AB012345-02 | Required handling |
|---|---|
| Exact token in funding statement, one consistent award | Verify that award |
| R44AB012345 or AB012345 | Abstain, insufficient detail |
| 2R44AB012345-03 or 2R44AB012345-02A1 | Reject this target, evaluate the named token independently |
| 1R43AB012345-01 | Reject this target, different activity |
| Exact token appears only in references | No support statement |
| Two distinct source awards share the full token | Abstain, collision |
| Two complete, unique award numbers in one statement | Retain both, one reviewed link per award |
| Missing document, unknown format or no source row | Keep separate unresolved reasons |

Keep one row per disclosure span and candidate award, including reviewer decisions and reason codes.
Aggregate verified rows to distinct award–family pairs. Keep the supporting publication IDs.
Count the union of families for portfolio totals. Never sum per-award counts as unique inventions.

## Validation sample

Use FY2016–2020 SBIR Phase II records by proposal award date, including direct Phase II.
Two reviewers independently label complete statements against the history without seeing system output.
A third resolves disagreements or preserves uncertainty. Sample independently of parser success.
Include projects with adjacent support years, amendments, supplements, different phases and unrelated awards from the same firm.
Keep a separate challenge set for these cases. Do not use its error rate as a population estimate.

Target 500 held-out awards with reviewed exact links. Target DoD 200, NIH 125, DOE 75, NSF 50 and NASA 50.
Add a separate 500-award sample without known links. Review potential assertions before calling any false.
Report agency shortfalls. Never substitute a project-only label to meet a quota.
Group related firms, projects and patent families together. Exclude pilot and calibration groups.
Audit model training overlap by family. Record unknowns. Pin split assignments, model revisions and input hashes.

## Tests and stopping rules

**Verification.** Compare strict matching with a baseline that assigns a project disclosure to every award under that project.
Use the same reviewed inputs. Count false assignments among adjudicated assertions and report the unresolved share of all assertions.
Report correct assignments divided by all reviewed exact links, plus abstention counts by reason.
Report conditional precision only when the denominator is nonzero. Bound precision by treating unresolved assertions both ways.
Any wrong-year or wrong-phase acceptance fails the challenge suite. Zero assertions cannot pass by default.

**Discovery.** Rank U.S. families with publications in the five years following each award.
Use the earliest eligible publication per family. Break ties by publication number and ranking ties by family ID.
Use identical title and abstract inputs without identifiers, firm names or funding statements.
Compare PatentSim and dense BGE-M3 on the same corpus. Keep BM25 as a lexical control.
Report out-of-window links and missing family mappings. Missing retrievals receive zero.
For each award score the inverse first exact family rank through 20 and zero thereafter.
Report mean reciprocal rank (MRR@20), Hit@20 and Recall@20. Require complete judgments for Precision@20.

Test the original +0.05 absolute MRR@20 hypothesis only on the full held-out benchmark.
Use 5,000 paired bootstrap draws of connected groups with seed 20270101. Average awards equally within each draw.
Reject if the 97.5th percentile is below +0.05. Require the 2.5th percentile above +0.05 to support the gain.
Otherwise report an inconclusive result. Report smaller runs as feasibility checks only.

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

Keep the disclosure decision ledger separate from the masked rankings.
Join them only for evaluation by source award key and family ID.
Credit only a family with an eligible publication naming the complete queried award.
Report wrong-year and wrong-phase counts separately from missing disclosures.
