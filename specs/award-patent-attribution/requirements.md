# Patent attribution to a specific SBIR award — requirements

**Research question anchor:** C2 — [Innovation and knowledge generation](../../docs/research-questions.md#c2-relational-tier-2)

**Target epistemic tier:** `exploratory`

- **Lifecycle status:** Gated backlog. Start when complete disclosure identifiers and a pinned award history can be audited together.
- **Audience:** SBIR research analysts. This design is non-citable.

Can a patent disclosure identify one specific public SBIR award record without crediting a neighboring award?
A project may have several support years. The same firm can hold every award under consideration.

## Done when

An analyst can trace each asserted match to the named award and the disclosure.
The evaluation separates retrieval failures, wrong awards, missing detail and deliberate abstentions.

## Acceptance criteria

**R1.** Preserve raw identifiers, source rows, document spans and all competing records. Resolve uniqueness against the complete pinned history before cohort filtering.

**R2.** Require a reviewed funding statement and an exact full agency identifier. Refuse partial, contradictory, ambiguous and unsupported cases.

**R3.** Prevent repeated publications from multiplying award credit. Preserve several awards only when the disclosure explicitly names each one.

**R4.** Measure exact assignment precision and coverage separately from text retrieval. Test near misses and report abstention reasons.

## Scope limits

Exclude project-only credit, nearest-year substitution, fractional budget allocation and returns on investment.
A disclosure establishes acknowledged support only. It cannot assign exclusive credit or establish causation.

See the [design](design.md) and [verification tasks](tasks.md).
