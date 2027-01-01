# Technical similarity between awards and patents — design

## Decision

Would a model change give an analyst at least one more technically relevant family per 20 results?
Use the existing [ModernBERT client](../../packages/sbir-ml/sbir_ml/ml/modernbert_client.py) as a local reference.
Compare PatentSim against dense BGE-M3 as the primary contrast. Include BM25 as a lexical control.
Run each on the same frozen collection. Do not filter candidates by company or funding disclosure.

## Sample and grain

Use [verified award exports](../../sbir_etl/extractors/sbir_award_export.py) and
[versioned award keys](../../sbir_etl/identity/sbir_awards.py) with profile `sbir-source-v2`.
Select FY2016–2020 SBIR Phase II records by proposal award date. Include direct Phase II.
Draw 100 held-out queries with seed 20270101, targeting 20 each from DoD, NIH, DOE, NSF and NASA.
Sample one award per firm without replacement. Report shortfalls and missing abstracts by agency.
Reserve separate firms and solicitation topics for rubric calibration. Exclude pilot queries from evaluation.

For each query, rank U.S. publications in the five years after the award date.
Keep one title and abstract per family, using the earliest eligible publication and then publication number.
Keep the family map version and report missing identifiers. Exclude families used in calibration.
A family in several rankings contributes once per query. Keep related queries together if the same target family recurs.
If the full corpus is unavailable, identify the restricted corpus and withhold the full-corpus decision.

## Review without funding cues

Strip names, award numbers, assignees, acknowledgments and organization identifiers before ranking and review.
Pin checkpoint revisions, token limits, prefixes, pooling, truncation and software versions.
Use cosine similarity for dense vectors. Break ties by family ID. Pool the first 20 families from every run.
Add five seeded same-class alternatives per query where available. Shuffle the union and conceal ranks and model names.
Reviewers record a short passage from each text to justify the technical judgment.

| Grade | Rule | Example |
|---|---|---|
| 2 | Same problem and substantially shared mechanism | Both measure strain from a shift in fiber Bragg wavelength |
| 1 | Shared purpose or component only | A resistive strain gauge serves the same purpose |
| 0 | No substantive technical overlap | Both mention aerospace applications only |
| Unknown | Insufficient technical detail | An abstract omits the measurement principle |

Count only grade 2 for precision. A third blinded reviewer resolves disagreements or preserves unknown.
Report raw agreement and the confusion matrix before adjudication.
Keep fields for award key, family, representative publication, reviewer, passages, grade and adjudication.
Store ranks and scores separately until review closes. Freeze the pool before unblinding.
A new system requires additional judgments for previously unseen results.

## Scoring and decision rule

Require at least 20 eligible families per query. Report each exclusion.
Calculate Precision@20 as the grade-2 count divided by 20. Count empty retrieval slots as misses.
For unknown judgments show lower and upper bounds by assigning none or all of them grade 2.
Compute the paired mean on queries with complete judgments for both systems. Report the fraction retained.
Report nDCG@10 with gains 0, 1 and 3 against the judged pool. Flag undefined ideal rankings.
Do not infer corpus recall from a pooled review.

The proposed gain is +0.05 absolute Precision@20. Use 5,000 paired bootstrap samples with seed 20270101.
Resample connected groups of queries sharing a firm or verified relevant family.
Use the 2.5th and 97.5th percentiles. Report group counts and the largest group.
Require a complete primary pool. If the lower bound exceeds +0.05, advance to replication.
Reject the proposed gain if the upper bound falls below +0.05. Otherwise report uncertainty.
Show separate errors for same-firm alternatives, similar terminology and different mechanisms.
Retain input hashes, split assignments and per-query differences for replay.

## Replay contract

Use the half-open fiscal interval from 2015-10-01 to 2020-10-01, excluding the end date.
Use the proposal award date as day zero. Exclude day zero and include the fifth anniversary.
Require coverage through that anniversary. Count censored queries separately.
Freeze the candidate manifest before scoring. Stop on a changed checksum or missing identity map.
Record checkpoint revisions, text fields, masks, truncation, pooling, seeds and software versions.
Keep ranks for every system, including empty lists. Do not drop failed queries silently.

Keep one evaluation row per award key, family ID and system. Join judgments only after freezing ranks.
Report judgment coverage at 20 per system and the count of queries with no grade-2 judgment.
A fully judged list with no relevant result scores zero precision.
