---
Type: Overview
Maintainer: Conrad Hollomon
Last-Reviewed: 2026-09-27
Status: active
---

# Research Outputs

This page shows which questions each research note or report helps answer, how
much confidence to place in it, and which data it covers. See
[research-questions.md](../research-questions.md) for the full list of questions.

Do not present an output's substantive claim as approved evidence unless its linked
`studies/<study-id>/study.yaml` file says `approved`. A working pipeline or a dated
report may still be early research. See [evidence levels](../steering/epistemic-tiers.md)
and [study requirements](../../studies/README.md) for the review rules.

Every document in this directory should open by declaring its reader — a
`**Prepared for:**` or `**Audience:**` header line. A doc addressed to policy
staff or program officers is signed up for plain language and findings-first
ordering (the policy briefs are the model); a doc declared for maintainers may
be as technical as it needs to be. Technical appendices linked from a plain
brief count as maintainer-facing.

## R&D allocation costs

| Output | Questions | Evidence status | Data covered |
| --- | --- | --- | --- |
| [Allocation transaction costs](allocation-transaction-costs.md) | C4 | Reproducible study (`studies/allocation-transaction-costs`); not approved for citation | NIH SBIR/STTR vs R01-equivalent, FY2015–2025 |

## Capital formation, exits, and firm pathways

| Output | Questions | Evidence status | Data covered |
| --- | --- | --- | --- |
| [Form D fundraising analysis](sbir-form-d-fundraising-analysis.md) | F1, F3 | Retired study; former v1 numbers suppressed, no current result | Rebuild gated on pinned issuer-scoped `corroborated-person-v2` inputs |
| [DoD Form D leverage](dod-form-d-leverage.md) | A3, A4, F3 | Historical v1 breakdown; numerical claims retired pending rebuild | Combined 2026-06-21; stale after tier-rule change |
| [Form D data dictionary](form-d-data-dictionary.md) | F1, F3 | Reference for versioned fields and unresolved confidence scope | Current `corroborated-person-v2` schema |
| [NSF Phase I to Phase II baseline comparison](agency-private-capital-phase1-nsf.md) | B2, B3, F3 | Exploratory Phase 1 review; non-citable with incomplete outcomes | Pinned SBIR.gov snapshot (219,500 rows); NSF Phase I firms, 2015–2019 |
| [Public private-capital baseline candidates](private-capital-published-baselines.md) | F2 | Exploratory cite-only candidates; not loaded into the live registry | Carta Q4 2025 reports; Yearbook 2025–2026 PDFs |
| [Agency private-capital Phase 2 method](agency-private-capital-phase2-form-d.md) | B2, B3, F3 | Compares matched groups; does not prove cause and effect | No fixed published run |
| [Form D control-identity universe audit](agency-private-capital-form-d-control-universe.md) | Not stated | Exploratory identity staging audit; non-citable; not a matched control cohort | SEC DERA Form D quarterly archives 2009Q1–2024Q4; SBIR.gov snapshot (219,500 rows) |
| [M&A exit analysis](sbir-ma-exit-analysis.md) | A4, F1, F2 | Retired combined result; Form D-dependent counts suppressed | Historical method from 2026-04-23; rebuild gated |
| [Capital-pathway cohorts](sbir-pathway-cohorts.md) | F1, F2 | Historical v1 cohort; current counts suppressed pending v2 rebuild | 2026-06-23 materialization |
| [NASA, Air Force, and DOE commercialization outcomes](nasa-air-force-doe-commercialization-outcomes.md) | B2, B3, F1, F2, F3 | Exploratory multi-channel comparison; non-citable | First Phase II cohorts; 3-, 5-, and 10-year windows through 2024-12-31 |
| [Form D and M&A-candidate cross-enrichment](form-d-ma-cross-enrichment.md) | B2, B3, F1, F2, F3 | Exploratory provenance and candidate-relationship layer; non-citable | Current Form D and public-record M&A-candidate files; three-agency analysis test case |
| [UCC-1 pilot](sbir-ucc1-pilot.md) | F1 | Retired cohort-dependent result; source-access observations retained | Historical California probe; 2026-05-16 |
| [Debt financing and security interests](sbir-debt-financing-assessment.md) | Not stated (the F1 secured-debt question links here) | Exploratory and non-citable; 30-concern pilot counts show source coverage only | Public records reviewed through 2026-11-19; pilot firms chosen from FY2020–FY2024 Phase II awards |
| [California UCC API notes](ucc1-bizfileonline-api.md) | E5, F1 | Reference for the data source; not a research result | Web addresses recorded 2026-05-16 |
| [SEC EDGAR learnings](sec-edgar-sbir-learnings.md) | E5, F1, F2 | Notes on implementation and source behavior | Observations from 2026-04-19 and 2026-04-22 |

## Procurement, transition, and industrial-base research

| Output | Questions | Evidence status | Data covered |
| --- | --- | --- | --- |
| [DoD industrial-base concentration](dod_supply_chain_initial_analysis.md) | A1–A3 | Early descriptive starting point | FY2012–FY2025; main results use FY2021–FY2025 |
| [SBIR entities in defense-critical NAICS codes](defense_critical_naics_sbir_analysis.md) | A1, A2, B2, B3, D1, E2, E3 | Exploratory public-data screening; non-citable | Public procurement Oct 2008–Jul 2026; SAM extract 2026-09-07; SBIR archive 2026-09-07 |
| [SBIR awardees in the observed defense supply network](sbir_dib_supply_network.md) | Not stated | Exploratory (no tier stated); reported subcontract edges, not supply dependency | USAspending DoD contract subawards FY2021–FY2025; local SBIR.gov registry |
| [Federal subawards to SBIR/STTR awardees](sbir_subaward_totals.md) | DIB integration | Exploratory; non-citable; reported first-tier subawards, not revenue share | USAspending subawards FY2021–FY2025, all agencies; SBIR.gov bulk file pulled 2026-12-16 |
| [NSF SBIR defense-funding lineage plan](nsf_sbir_defense_funding_plan.md) | Not stated | Exploratory (no tier stated); plan marked implemented; does not tie a specific NSF award to a DoD procurement | Baseline DoD subawards FY2021–FY2025; NSF snapshot date not stated |
| [Massachusetts unmanned-systems readout](massachusetts_unmanned_systems_sbir_readout.md) | Not stated | Exploratory and non-citable discovery input; 238-award reviewed total cannot be regenerated | SBIR.gov snapshot timestamped 2026-04-01; award years 1992–2026 |
| [GSA and OTSB Phase III analysis](sbir-phase3-gsa-otsb-analysis.md) | B2, B3 | Working keyword analysis; known to miss some award codes | FY2008–FY2026 sources assembled 2026-06-28 |
| [Phase II→III latency method](../phase-transition-latency.md) | B3 | Method works in the pipeline; not an approved finding | Uses the data selected for each pipeline run |
| [STTR partner-effect feasibility](sttr-partner-effect-feasibility.md) | A4, B1–B3, E3, E5, F1, F3 | Exploratory Phase 0 availability and sample-size audit; non-citable; no model run | Public SBIR.gov snapshot retrieved 2026-09-07 plus local outcome-artifact gate checks |
| [Follow-on multiplier method](../follow-on-multiplier-analysis.md) | A3 | Method works; testing against real outcomes is still open | Uses the selected SBIR and USAspending inputs |
| [Multiplier repeatability test](../follow-on-multiplier-reproducibility.md) | A3 | Automated test with made-up edge cases; not a program estimate | Test data only |
| [Commercialization benchmark method](../commercialization-benchmark-methodology.md) | B3 | Method is documented; this repository cannot recreate the local audit | FY2026 local audit described in the document |
| [Monthly procurement-transition report](../procurement-transition-report.md) | B4, E6 | Instructions for producing a report; not research evidence | Current public-source pipeline |

The Phase III census has its own formal study record. The
[study file](../../studies/phase-iii-census/study.yaml) is the clock:
`reproducible`, not validated or citable. The
[February 2026 data-build record](../../studies/phase-iii-census/materialization-2026-02-06.md)
holds the census ladder, the sensitivity grid, and the blocking one-factor check. The
2026-08-03
[identity-eligibility](../../studies/phase-iii-census/identity-eligibility-audit-2026-08-03.md),
[exact-match balance](../../studies/phase-iii-census/control-matching-audit-2026-08-03.md),
and [fixed-seed placebo](../../studies/phase-iii-census/placebo-results-2026-08-03.md)
audits are recorded. [Matched negative-control outcomes](../../studies/phase-iii-census/negative-control-outcomes-2026-08-03.md)
are descriptive only, and only within the frozen exact-match common-support subset: SBIR
firms clear the full criteria set about 2.10× as often as controls, with a 0.853 overlap
coefficient, computed on 712 of 12,042 exact-UEI SBIR firms (5.91%) and 1,029 of 843,777
screened-negative controls — 4,827 of the 5,539 match-eligible treated firms matched zero
controls. That ratio is not a population-wide rate. The placebo is one preregistered
falsification, not labeled validation.

The study file records four standing limitations, not one. The materialized placebo is a
single non-uniform cyclic derangement rather than an inferential permutation distribution,
and labeled validation remains unresolved, so no headline census cell, undercount claim, or
statutory Phase III interpretation is authorized. Negative-control inference is restricted
to the frozen exact-match common-support subset and does not generalize to unmatched Phase
II firms. Exact UEI matching misses acquisitions, successors, and UEI changes. And an
uncoded lineage proxy is not proof of a statutory Phase III award.

## Economic and fiscal methods

| Output | Questions | Evidence status | Data covered |
| --- | --- | --- | --- |
| [Open-source tax-impact modeling](open-source-tax-impact-modeling.md) | D2, D3 | Early comparison written before a formal spec | Dated 2026-04-19 |

The maintained pipeline guide is [SBIR fiscal analysis](../fiscal/sbir-fiscal-pipeline-guide.md).

## Technology-area reports

Start with the policy brief for a plain summary. The findings and method documents
explain how firms were selected and what the results cannot show.

| Area | Questions | Evidence status | Data covered |
| --- | --- | --- | --- |
| Nanotechnology: [brief](nanotech_sbir_policy_brief.md), [findings](nanotech_sbir_transition_findings.md), [method](../nano-phase3-methodology.md) | A1, A2, B2, B3, C1 | Early estimates; all Form D-dependent figures retired pending v2 rebuild | SBIR.gov FY2025; USAspending FY2024; PatentsView March 2026; historical v1 Form D |
| Hypersonics: [brief](hypersonics_sbir_policy_brief.md), [findings](hypersonics_sbir_transition_findings.md) | A1, A2, B2, B3, C1 | Early firm group built from several signals; outcome rates are unavailable | SBIR.gov through FY2025 |
| Quantum information science: [brief](quantum_information_science_sbir_policy_brief.md), [findings](quantum_information_science_sbir_transition_findings.md) | A1, A2, B2, B3, C1 | Early firm group built from several signals; outcome rates are unavailable | SBIR.gov through FY2025 |

## Research planning and communication

- [Literature replication roadmap](literature-replication-roadmap.md) — exact published-sample
  replications followed by separately reported current-data extensions, ordered from public-data
  descriptive studies through restricted-data causal studies. Several orders route into specs that
  are gated or de-tiered in the [status registry](../../specs/status.md); check it before starting.
- [Literature corpus triage](literature-corpus-triage.md) and
  [inventory CSV](literature-corpus-inventory.csv) — the 51 report PDFs supplied 2026-09-17,
  mapped to roadmap orders with per-document text-layer quality and SHA-256. The corpus is deep on
  Order 1 and contributes benchmark context only to Orders 3 and 5. Read this before staging any
  historical source cuts: the files are already inventoried.
- [Corpus gap assessment](corpus-gap-assessment.md) — what the 51-document corpus still lacks,
  ranked by what each item unlocks for the annual-report replication and roadmap Orders 3 and 5.
  Questions not stated; exploratory (no tier stated). Covers SBA reports 1990–2022 and
  SBIR.gov export vintages 2026-05-11, 2026-08-30, and 2026-09-17.
- [Source acquisition for Orders 3 and 5](source-acquisition-orders-3-5.md) — identifiers and
  exhausted retrieval routes for the closed-access works behind roadmap blockers B5 and B6.
  Questions not stated; exploratory (no tier stated); an acquisition record, not a research
  result. OpenAlex checked as of 2026-09-17.
- [Literature map and citation audit](literature-map/README.md) — research published
  from 2019–2026 and missing coverage across question areas A–F. The CSV is
  refreshed manually from OpenAlex (`make literature-map`); authored memos are not.
- [Solicitation document and requirement evidence plan](solicitation_document_evidence_plan.md) —
  bounded acquisition, linkage, attachment parsing, and classifier gates for A1 and E5; Phase 1 is
  implemented, but this remains a plan rather than research evidence.
- [Solicitation source coverage spike status](solicitation_source_coverage_status.md) — current
  Phase 0 adapter decisions and the pinned SBIR.gov bulk award linkage baseline.
- [Government-policy demo plan](../guides/government-policy-demo-plan.md) —
  what to show each audience and in what order; not an evidence source.
