# Technical similarity between awards and patents — requirements

**Research question anchor:** C2 — [Innovation and knowledge generation](../../docs/research-questions.md#c2-relational-tier-2)

**Target epistemic tier:** `exploratory`

- **Lifecycle status:** Gated backlog. Start when family metadata and two independent technical reviewers are available.
- **Audience:** SBIR research analysts. This design is non-citable.

Can an analyst find patents that solve the same technical problem by a similar mechanism?
A competing firm's invention can qualify. A patent naming the award may describe a different technical contribution.

## Done when

An analyst can compare ranked lists under blinded judgments and inspect disagreements about the underlying mechanism.
The output gives the number of relevant families per 20 reviewed results.

## Acceptance criteria

**R1.** Sample without using known patent links. Pin the award and patent snapshots, family map, random seed and query split.

**R2.** Give all systems the same masked texts and eligible families. Preserve harder cases and report corpus exclusions.

**R3.** Obtain two independent judgments per pooled pair. Retain both original judgments and the resolution of disagreements.

**R4.** Report paired Precision@20 and coverage. Withhold point estimates for unresolved lists. Release a reproducible error table.

## Scope limits

Exclude funding decisions, ownership, award attribution, commercialization and causal effects.
Do not change the [maintained ModernBERT layer](../modernbert-analysis-layer/requirements.md) or production defaults.

See the [design](design.md) and [verification tasks](tasks.md).
