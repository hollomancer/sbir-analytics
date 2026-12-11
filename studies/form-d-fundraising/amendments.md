# Form D Fundraising Study — Freeze and Amendment Log

This file records the lifecycle change to the previously frozen design. Git history preserves the
original bytes and the manifest preserves its former digest.

## Revision 0 — Historical person-or-ZIP design

- **Date:** 2026-04-23.
- **Rule:** The unversioned historical behavior is now named `person-or-zip-v1`.
- **Frozen design SHA-256:**
  `5459e2eea7b689b8f5e5e4ea0803b991328e488c32703eb7a730409bc2e99f2b`.
- **Result status:** The study later reported program, matched-firm, agency, and PIF cross-link
  numbers from local gitignored inputs. It was reproducible but never validated or citable.

## Revision 1 — Corroborated-person rule and retirement

- **Authority and date:** 2026-09-12 lifecycle repair requested before PR #717 may merge.
- **Reason:** Realistic distinct-person pairs can exceed the fuzzy person threshold. No threshold
  cleanly separates true matches from collisions, so a person hit alone may no longer reach high.
- **Rule impact:** `corroborated-person-v2` keeps exact ZIP as sufficient for high and requires a
  person hit to have exact-ZIP or state corroboration. Person alone is medium. The scorer preserves
  the named v1 behavior for historical interpretation and persists the selected rule on every new
  confidence object.
- **Migration impact:** A deterministic offline rescorer can reassign stored tiers atomically from
  existing signal values. It cannot establish that two aggregate signals came from the same filing
  or issuer.
- **Aggregation finding:** The historical producer pooled confidence inputs across every filing on
  a company record, potentially across CIKs. The historical PIF audit also discarded a CIK link
  when the same company pair first matched on a person and treated several aggregate profiles as
  risk-free. Revision 1 retains both link types and treats its output as a review queue only.
- **Visible results at amendment:** The retired findings page contained the complete v1 numerical
  tables. PR #717 also reported local, unpinned counts of 193 high-to-medium record changes overall
  and 11 among business-combination records. Those counts cannot be reproduced from this checkout
  because the input corpus is absent; they are not adopted as Revision 1 results.
- **Evidence impact:** The study moves from `reproducible` to `retired`; its materialization gate is
  closed. All v1 numbers are withdrawn from current findings, demo guidance, research-question
  status, and downstream cohort descriptions. No v2 result exists.
- **Revision 1 design SHA-256:**
  `fd15408ec51295b28ea314020ffeaccaa7c900e2e290bd874c8dbffe60079440`.
- **Freeze status:** Revision 1 is frozen as a no-result rebuild protocol. A future result requires
  every gate in `design.md`, a new amendment, and new artifact hashes.

## Revision 2 — Name-gated successor rule

- **Authority and date:** 2026-11-21. The repository owner adopted `name-gated-v3` as the successor
  rule, replacing `corroborated-person-v2`.
- **Reason:** The Form D matcher audit recorded in `docs/data/form-d-name-gated-v3.md` found these
  defects in the name match and tier rule:
  - The index matcher used `token_set_ratio`, which scores 100 when one name's tokens are a subset
    of the other's.
  - The index matcher kept the first candidate at or above 85, not the best candidate.
  - The detail fetch set every name score below 0.85 to 0.85.
  - A missing filing state counted as neutral, so a name-only record could reach medium.
  - An exact ZIP alone gave high, also for a fuzzy company name.
- **Rule impact:** `name-gated-v3` treats a missing signal as no evidence. An exact company name
  reaches high with exact ZIP, or with an agreeing person and state. A fuzzy company name reaches
  high only with exact ZIP and an agreeing person. The person signal is a 0/1 agreement on family
  and given names. The scorer keeps `person-or-zip-v1` and `corroborated-person-v2` as named
  historical rules.
- **Known limits:** The 0.85 `token_sort_ratio` threshold is carried over and not calibrated. The
  audit's blind review was done by the analysis agent and was not adjudicated. v3 accepts some
  false negatives: nicknames do not agree, and a name that still holds a non-ASCII letter after
  folding is not read.
- **Evidence impact:** The study stays `retired`. No estimate is authorized or promoted. The
  materialization gate stays closed until a complete `name-gated-v3` rebuild is pinned by hash,
  size, and row count and every other gate in `design.md` is closed.
- **Supersession:** This entry supersedes the rule line in `design.md` that names
  `corroborated-person-v2` as the current rule. `design.md` is left unchanged at its Revision 1
  hash as the record of the earlier design.
- **Design SHA-256 (unchanged from Revision 1):**
  `fd15408ec51295b28ea314020ffeaccaa7c900e2e290bd874c8dbffe60079440`.
