# Research notebook migration backlog

This inventory applies the notebook-first workflow without turning operational scripts into
notebooks or maintaining two copies of the same calculation.

Status meanings:

- **Companion added** — an example notebook now reads the canonical artifacts and demonstrates the
  investigative workflow.
- **Candidate** — add a notebook when this question is next revisited.
- **Keep automated** — the file is operational, scheduled, mutating, or a verifier; it should not be
  ported to a notebook.

## Wave 1 — companion notebooks added

| Research thread | Existing canonical computation | Notebook |
|---|---|---|
| Technology-area cohort construction and contamination review | `build_tech_area_cohort.py`, `build_nano_cohort.py`, `verify_tech_area_figures.py` | `examples/technology_area_cohort_review.ipynb` |
| Commercialization-channel coverage and overlap | `nano_form_d_temporal.py`, `nano_ws1_contract_evidence.py`, `nano_ws2_resolve_no_uei.py`, `nano_ma_signal.py`, `nano_capture_recapture.py` | `examples/commercialization_channels_review.ipynb` |
| Dark-majority secondary evidence | `nano_dark_firm_liveness.py`, `nano_dark_firm_trademarks.py`, `nano_alias_expanded_evidence.py`, `nano_ws5a_subawards.py`, `nano_capture_recapture.py` | `examples/dark_majority_review.ipynb` |

These notebooks do not replace the scripts. They replace the ad hoc cycle of inspecting CSVs,
running one-off snippets, and manually transferring intermediate observations into prose.

## Wave 2 — companion notebooks added

| Candidate investigation | Starting source | Notebook |
|---|---|---|
| Time to first commercialization signal | `nano_survival_analysis.py` | `examples/time_to_first_signal_review.ipynb` |
| Acquisition evidence and deal terms | `nano_prime_acquisitions.py`, `nano_prime_edgar_filings.py` | `examples/prime_acquisitions_review.ipynb` |
| Subaward leverage | `nano_subaward_leverage.py` | `examples/subaward_leverage_review.ipynb` |
| Dark-firm registry evidence | `nano_ws5b_sam_status.py`, `nano_ws5c_sector_registries.py` | `examples/dark_firm_registry_evidence_review.ipynb` |
| Maintenance-fee lapse evidence | `nano_dark_firm_maintenance_lapses.py` | `examples/maintenance_fee_lapse_review.ipynb` |
| Survey frame design | `nano_survey_frame.py` | `examples/survey_frame_review.ipynb` |
| Agency/private-capital comparisons | `run_benchmark_analysis.py` and agency comparison assets | `examples/agency_private_capital_review.ipynb` |
| Per-firm commercialization audit | `audit_one_firm.py` | `examples/firm_commercialization_audit_review.ipynb` |

As in Wave 1, these are companion views over the canonical artifacts — the scripts remain
the repeatable computation layer, and each notebook degrades to a "run the generator first"
message when an artifact is absent.

## Wave 3 — companion notebooks added

| Candidate investigation | Starting source | Notebook |
|---|---|---|
| Supplier-share census | `build_supplier_share_census.py` | `examples/supplier_share_census_review.ipynb` |

The supplier-share companion keeps missing venture-search coverage visible, reviews the frozen
sensitivity grid, and never substitutes notebook calculations for the canonical producer.

## Wave 3 — policy-response companion notebooks

| Investigation | Canonical computation | Notebook |
|---|---|---|
| SBIR registration and procurement evidence in SBA's defense-critical NAICS codes | `defense_critical_naics_sbir.py` | `explorations/a_defense_critical_naics_sbir.ipynb` |

This policy-response analysis remains exploratory and non-citable. Registration, procurement,
positive post-Phase-II transactions, clean-pre-index qualifying awards, and literal first-observed
target entry are maintained as separate estimands. Its identity-review workstream also keeps a
generated low-name-continuity queue separate from a tracked, evidence-backed corporate-history
crosswalk. Corporate events, federal contract novations, and dollar-attribution treatments remain
separate review axes; missing reviews stay `unreviewed`.

## Active explorations

Question-driven work under `notebooks/explorations/`. These are not companions to a
canonical generator; they stay `exploratory` and non-citable until explicitly promoted.

| Investigation | Question | Notebook | Status |
|---|---|---|---|
| Negative-control screen coverage | B2 — do identifier-poor SAM candidates pass the Phase III negative-control screen unscreened? | `explorations/b2_control_screen_unscreenable_candidates.ipynb` | Active. Feeds a possible amendment to the frozen `phase-iii-census` spec; not itself a census number. |
| STTR partner-type × commercialization channels | B1 / B3 — among STTR Phase II firms, do observed Phase III / Form D / M&A rates differ by a coarse RI partner-type heuristic? | `explorations/b1_sttr_partner_type_commercialization.ipynb` | Active. Not RQ2; not the frozen partner-type classifier. |
| Funded STTR collaboration-network atlas | B1 — across canonical funded STTR awards in one pinned raw export, what do first-observed and repeated firm–RI dyads, concentration, partner reuse, agency/year variation, and RI-name missingness look like? | `explorations/b1_sttr_collaboration_network.ipynb` | Active. One-pinned-export funded-portfolio description using unresolved surface names; not a federal census, applicant analysis, partner-type classification, or causal estimate. |
| STTR spinout-vs-subcontract (RQ1) data availability | B2/RQ1 (spec-local anchor, distinct from the canonical B2) — is the public data the frozen classification cascade would consume actually present locally, independent of the `open-questions.md` freeze gate? | `explorations/sttr_rq1_data_availability.ipynb` | Active. Input-availability probe only; does not implement or run the cascade. |
| STTR RI partner-effect feasibility | B3 with B1/B2/A4/F1/F3/E3/E5 dependencies — are repeated Phase I partner strings, geography/density inputs, outcome links, and scope-only fields adequate to preregister a partner-variance gate model? | `explorations/b3_sttr_partner_effect_feasibility.ipynb` | Phase 0 complete; Phase 1 deferred 2026-11-16 (see readout stop condition). Exploratory / non-citable; no outcome joined to RI, density tier formed, or model run. |
| STTR vs. SBIR award-record timing readiness | C4 / B3 boundary — within observed agency × solicitation × phase × solicitation-year strata, where do source-labeled award-record intervals differ and where is date coverage sufficient to compare them? | `explorations/c4_sttr_award_timing_friction.ipynb` | Active. Awardee-only readiness and within-stratum diagnostics; no submission/review clock, pooled faster/slower claim, causal effect, or administrative-friction estimate. |
| Top-10 incumbent repeat-winner displacement exposure | A-CP7 — how much Phase I capacity do the ten highest *prior*-award-count firms absorb, and what is the mechanical reallocation capacity toward first-time and low-volume incumbents? | `explorations/a_cp7_top10_repeat_winner_displacement.ipynb` | Active. Exploratory crowd-out **proxies** only; no applicant file, not causal, not a Status upgrade. |
| NASA–Air Force–DOE post-Phase-II commercialization outcomes | B2 / B3 / F1–F3 — how do observed federal-contract, Form D, and public M&A signals compare after first Phase II? | `explorations/b2_three_agency_commercialization_outcomes.ipynb` | Active. Canonical generator-backed analysis; exploratory and non-citable. |
| STTR program-preserved translational outcomes | B3 — which STTR-specific outcomes survive program stratification, and what same-firm Phase I→II patterns are observable now? | `explorations/b3_sttr_translational_outcomes.ipynb` | Active. Program-preservation audit plus right-censored award-history description; Phase II→III and effectiveness claims withheld where current marts drop program. |
| Prospective SBIR M&A dated signal study | F1 — what dated observed M&A signals are present in a newly reviewed SBIR firm frame with inclusive Proposal Award Date selection through 2026-08-29 UTC (source-row cutoff in one pinned provider object, not an as-of firm universe)? | `explorations/sbir_ma_dated_signal_study.ipynb` | Blocked pre-run protocol. Sources acquired privately under operator authorization (amendments 1, 3, 5, 6) and a source-field predicate observed (amendment 7), and a private filing-level identity review queue prepared (amendment 8); automated identity decisions, aggregation, numerical output, and April-result reproduction all remain blocked. Exploratory and non-citable pending human source/privacy/license approval and blinded validation design. |
| M&A snippet extractor eval | F1 M&A exit / F2 acquirer-type (inventory) — does the keyword verifier miss suffix-stripped names and confirm talks-only, and is a structured LLM prompt worth an opt-in next PR? | `explorations/ma_discovery_extractor_eval.ipynb` | Active. Exploratory / non-citable. Default path is fixtures + keyword + gold-replay mock; live OpenAI is env-flagged and off. |
| Patent retrieval from award texts | C2 — does PatentSim rank disclosed project links above dense BGE-M3? | `explorations/c2_patent_retrieval_pilot.ipynb` | Exploratory NIH pilot. The 500-award test remains open. |
| M&A discovery sample-run review | F2 / A4 — Form-D-missing web-search confirmation under `studies/ma-discovery-recall`. | (CLI: `scripts/data/run_ma_discovery_sample.py`) | Blocked on a licensed snippet cut and a 20-row human medium-row review. Exploratory; not Computable. |

## Keep automated — not notebook candidates

- Downloads and external ingestion: `download_sbir.py`, `download_sam_gov.py`,
  `download_uspto.py`, `download_uspto_browser.py`, `extract_b82_patents.py`.
- Refresh and pipeline checks: `profile_sbir_inputs.py`, `awards_refresh_validation.py`,
  `run_sbir_ingestion_checks.py`, `run_sbir_enrichment_check.py`.
- Recurring products and migrations: `weekly_awards_report.py`,
  `build_phase3_prospect_digest.py`, `migrate_nano_report_artifacts.py`.
- Publication verification: `nano_verify_report_figures.py`, `verify_tech_area_figures.py`.

## Promotion queue

Large research scripts should be made library-first when revisited. The notebook is the caller and
narrative—not the destination for another 500–1,000 lines of embedded business logic. In
particular, extract reusable computations from `build_tech_area_cohort.py`,
`nano_prime_acquisitions.py`, and `run_benchmark_analysis.py` before expanding their notebook
companions. Promotion is explicit tier work under `docs/steering/epistemic-tiers.md`; a companion
notebook does not make its source artifacts citable.
