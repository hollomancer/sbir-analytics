# Patent disclosures at the research project level — requirements

**Research question anchor:** C2 — [Innovation and knowledge generation](../../docs/research-questions.md#c2-relational-tier-2)

**Target epistemic tier:** `exploratory`

- **Lifecycle status:** Gated backlog. Start when a pinned project crosswalk and reviewable disclosure text are available.
- **Audience:** SBIR research analysts. This design is non-citable.

Can an analyst recover patent families that explicitly acknowledge a funded Phase II project?
The project may span multiple award actions. The funding year may be absent.

## Done when

An analyst can inspect the exact disclosure span for each verified project link.
The comparison reports how early each system retrieves a documented family and how often a project remains unresolved.

## Acceptance criteria

**R1.** Define project identity by agency and program rules. Use the activity code for NIH. Never use firm identity as a project key.

**R2.** Require reviewed support language and a complete project identifier. Preserve document provenance and distinguish missing data from conflicting evidence.

**R3.** Keep the label source out of the retrieval text. Count distinct projects and patent families separately from supporting award records.

**R4.** Compare candidate ranking on a held-out set. Account for absent disclosures, shared families and label coverage independently of ranking quality.

## Scope limits

Exclude attribution to individual funding actions, technical similarity judgments, invention ownership and impact.
This experiment requires neither an award attribution system nor a new production service.

See the [design](design.md) and [verification tasks](tasks.md).
