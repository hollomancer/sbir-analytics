#!/usr/bin/env python3
"""Count federal first-tier subawards that go to SBIR/STTR awardees, all agencies.

Epistemic tier: exploratory. Not citable. The output says which SBIR/STTR
awardees appear as reported subawardees and how many dollars are reported.
It is not a revenue share: firm revenue is not public.

Matching and report-version handling reuse ``sbir_etl.supply_chain.subaward_network``:
exact subawardee UEI, then exact DUNS, to the SBIR.gov awardee registry. Exact-name
matches are reported apart as review candidates.

SBIR.gov fills current UEIs onto old award rows. After an acquisition, that UEI
can belong to the buyer, so an identifier match can credit a large company to a
small historical SBIR awardee. Each identifier match is therefore also checked by
name. The headline total counts only identifier matches whose subawardee name
agrees with the SBIR registry name (``NAME_AGREEMENT_THRESHOLD``, token-set
similarity on the ``recipient-v1`` profile), plus disagreeing matches that look
like renames: the names share a distinctive word or initials, or the pair is in
``_KNOWN_RENAMES``. Other disagreeing matches are reported apart.

Rows whose amount equals the digits of the subaward number are entry errors
and are held out. Some primes report running totals and others increments, so
the headline is given both as the sum of all rows and as the sum of the
largest row per subaward. With ``--prime-cache``, rows whose absolute amount is
larger than the prime award's total obligation on USAspending are also held out.

Source limits (USAspending subawards from SAM.gov/FSRS): first-tier only, reported
by the prime, subject to the FFATA reporting threshold, and incomplete. Absence
is not evidence of no subcontract work.

Usage:
    python scripts/data/sbir_subaward_totals.py \\
        --awards award_data_no_abstract.csv \\
        --subawards subawards_fy2021.zip ... subawards_fy2025.zip \\
        --output-dir reports/sbir_subaward_totals \\
        --prime-cache prime_award_cache
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime
from pathlib import Path
from urllib.parse import quote

import httpx
import pandas as pd

from sbir_etl.identity import (
    CompanyNameMetric,
    CompanyNameProfile,
    company_name_similarity,
    normalize_company_name,
)
from sbir_etl.supply_chain.subaward_network import (
    EvidenceGrade,
    build_sbir_awardee_registry,
    build_subaward_facts,
)

EPISTEMIC_TIER = "exploratory"
NAME_AGREEMENT_THRESHOLD = 0.8
USASPENDING_AWARD_URL = "https://api.usaspending.gov/api/v2/awards/{}/"
# Words too common to show that two company names are the same firm.
_GENERIC_NAME_WORDS = frozenset(
    """INC LLC LP L P CO CORP CORPORATION COMPANY LTD LIMITED PLC THE A AN OF AND SYSTEMS SYSTEM
    TECHNOLOGY TECHNOLOGIES TECH SOLUTIONS SOLUTION GROUP ASSOC ASSOCIATES RESEARCH ENGINEERING
    DEFENSE SERVICES SERVICE INTERNATIONAL INDUSTRIES ENTERPRISES ENTERPRISE GOVERNMENT FEDERAL
    SCIENCES SCIENCE LABS LAB LABORATORIES LABORATORY DESIGN CONSULTING HOLDINGS MISSION APPLIED
    ADVANCED INTEGRATION INTEGRATED DATA SPACE AEROSPACE ELECTRONICS INSTRUMENTS COMMUNICATIONS
    PRODUCTS MANUFACTURING DEVELOPMENT AMERICA AMERICAN US USA NA DS INCORPORATED WORKS POWER
    IMAGING GLOBAL AIR OCEAN MICRO BIO OPTICS ENERGY HEALTH MEDICAL""".split()
)
_LEGAL_SUFFIXES = frozenset({"INC", "LLC", "CORP", "CO", "THE", "LP", "LTD"})
# Renames of the same firm that share no name word, set by hand from public record.
_KNOWN_RENAMES = frozenset(
    {("INVINCEA LABS, LLC", "TWO SIX LABS, LLC"), ("CREE RESEARCH, INC.", "WOLFSPEED INC")}
)

_SUBAWARD_COLUMNS = [
    "prime_award_unique_key",
    "prime_award_piid",
    "prime_award_awarding_agency_name",
    "prime_awardee_uei",
    "prime_awardee_name",
    "subaward_sam_report_id",
    "subaward_number",
    "subaward_amount",
    "subaward_action_date",
    "subawardee_uei",
    "subawardee_duns",
    "subawardee_name",
    "subawardee_parent_name",
    "subaward_sam_report_last_modified_date",
]


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _read_zip(path: Path) -> list[tuple[str, pd.DataFrame]]:
    """Return (instrument, rows) for each contract or assistance CSV in one download."""
    frames: list[tuple[str, pd.DataFrame]] = []
    with zipfile.ZipFile(path) as archive:
        for name in sorted(archive.namelist()):
            if not name.endswith(".csv"):
                continue
            if "Contracts_Subawards" in name:
                instrument = "contract"
            elif "Assistance_Subawards" in name:
                instrument = "assistance"
            else:
                raise ValueError(f"unrecognized member {name!r} in {path}")
            with archive.open(name) as handle:
                frame = pd.read_csv(
                    handle,
                    dtype=str,
                    keep_default_na=False,
                    usecols=lambda column: column in _SUBAWARD_COLUMNS,
                )
            missing = sorted(set(_SUBAWARD_COLUMNS) - set(frame.columns))
            missing = [c for c in missing if c != "prime_award_piid" or instrument == "contract"]
            if missing:
                raise ValueError(f"{path}:{name} is missing columns {missing}")
            frames.append((instrument, frame.replace("", pd.NA)))
    return frames


def _words(name: str) -> list[str]:
    return re.sub(r"[^A-Z0-9 ]", " ", name.upper()).split()


def _name_link(registry_name: str, subawardee_name: str) -> bool:
    """True when the names share a distinctive word or one is the other's initials."""

    def distinctive(name: str) -> set[str]:
        return {
            w
            for w in _words(name)
            if w not in _GENERIC_NAME_WORDS
            and not w.isdigit()
            and (len(w) >= 3 or (len(w) == 2 and any(c.isdigit() for c in w)))
        }

    if distinctive(registry_name) & distinctive(subawardee_name):
        return True
    for left, right in ((registry_name, subawardee_name), (subawardee_name, registry_name)):
        right_words = set(_words(right))
        for drop in (_LEGAL_SUFFIXES, frozenset()):
            initials = "".join(w[0] for w in _words(left) if w not in drop)
            if len(initials) >= 3 and initials in right_words:
                return True
    return False


def _rename_class(registry_name: object, subawardee_name: object, parent_name: object) -> str:
    """Sort a name-disagreeing identifier match into renamed or not.

    renamed_no_other_parent: the names are linked and no parent with a different name
    is reported (the parent field is often empty).
    renamed_owned: the names are linked and the most often reported parent has a
    different name. That parent can be an old name of the same firm.
    no_name_link: no link; usually the identifier now belongs to a buyer.
    """
    if not isinstance(registry_name, str) or not isinstance(subawardee_name, str):
        return "no_name_link"
    known = (registry_name.upper(), subawardee_name.upper()) in _KNOWN_RENAMES
    if not known and not _name_link(registry_name, subawardee_name):
        return "no_name_link"
    profile = CompanyNameProfile.RECIPIENT_V1
    own_parent = not isinstance(parent_name, str) or normalize_company_name(
        parent_name, profile=profile
    ) == normalize_company_name(subawardee_name, profile=profile)
    return "renamed_no_other_parent" if own_parent else "renamed_owned"


def _match(registry: pd.DataFrame, paths: list[Path]) -> pd.DataFrame:
    matched: list[pd.DataFrame] = []
    parents: list[pd.DataFrame] = []
    for path in paths:
        digest = _sha256(path)
        for instrument, rows in _read_zip(path):
            agency_by_prime = (
                rows.dropna(subset=["prime_award_unique_key"])
                .drop_duplicates("prime_award_unique_key")
                .set_index("prime_award_unique_key")["prime_award_awarding_agency_name"]
            )
            parents.append(rows[["subawardee_uei", "subawardee_parent_name"]].dropna())
            rows = rows.assign(source_input_path=path.name, source_input_sha256=digest)
            facts = build_subaward_facts(registry, rows)
            facts["instrument"] = instrument
            facts["awarding_agency"] = facts["prime_award_unique_key"].map(agency_by_prime)
            facts["source_rows_read"] = len(rows)
            matched.append(facts)
    facts = pd.concat(matched, ignore_index=True)
    # A fact appears once per download that contains it. Keep the latest version.
    facts = facts.sort_values(
        ["source_last_modified", "subaward_sam_report_id"], na_position="first"
    )
    facts = facts.drop_duplicates(["sbir_organization_id", "subaward_fact_id"], keep="last")
    facts["name_agreement"] = [
        _name_agreement(registry_name, subawardee_name)
        for registry_name, subawardee_name in zip(
            facts["sbir_awardee_name"], facts["subawardee_name"], strict=True
        )
    ]
    # The parent company most often reported for each subawardee UEI.
    parent = (
        pd.concat(parents, ignore_index=True)
        .groupby("subawardee_uei")["subawardee_parent_name"]
        .agg(lambda names: names.value_counts().index[0])
    )
    facts["subawardee_parent_name"] = facts["subawardee_uei"].map(parent)
    disagree = facts["name_agreement"] == "disagree"
    facts.loc[disagree, "name_agreement"] = [
        _rename_class(registry_name, subawardee_name, parent_name)
        for registry_name, subawardee_name, parent_name in zip(
            facts.loc[disagree, "sbir_awardee_name"],
            facts.loc[disagree, "subawardee_name"],
            facts.loc[disagree, "subawardee_parent_name"],
            strict=True,
        )
    ]
    # Some primes type the subaward number into the amount field. Such a row
    # can add billions, so it is held out of every bucket.
    subaward_number = pd.to_numeric(
        facts["subaward_number"].astype("string").str.replace(r"\D", "", regex=True),
        errors="coerce",
    )
    facts["amount_is_subaward_number"] = (
        subaward_number.notna()
        & (facts["subaward_amount"].abs() >= 1)
        & ((facts["subaward_amount"].round() - subaward_number).abs() < 1)
    ).fillna(False)
    facts["fiscal_year"] = facts["subaward_action_date"].dt.year + (
        facts["subaward_action_date"].dt.month >= 10
    ).astype(int)
    return facts


def _name_agreement(registry_name: object, subawardee_name: object) -> str:
    if pd.isna(registry_name) or pd.isna(subawardee_name):
        return "missing"
    score = company_name_similarity(
        registry_name,
        subawardee_name,
        metric=CompanyNameMetric.TOKEN_SET,
        profile=CompanyNameProfile.RECIPIENT_V1,
    )
    return "agree" if score >= NAME_AGREEMENT_THRESHOLD else "disagree"


def _concentration(by_firm: pd.Series) -> dict[str, float]:
    ordered = by_firm.sort_values(ascending=False)
    total = float(ordered.sum())
    if not total:
        return {}
    top_1pct = max(1, round(len(ordered) * 0.01))
    return {
        "top_10_firms_share": round(float(ordered.head(10).sum()) / total, 4),
        "top_1pct_firms_share": round(float(ordered.head(top_1pct).sum()) / total, 4),
        "median_firm_amount": round(float(ordered.median()), 2),
    }


def summarize(registry: pd.DataFrame, facts: pd.DataFrame) -> dict[str, object]:
    entry_errors = facts[facts["amount_is_subaward_number"]]
    facts = facts[~facts["amount_is_subaward_number"]]
    over_prime = facts[facts["exceeds_prime_obligation"]]
    no_obligation = int((~(facts["prime_total_obligation"] > 0)).sum())
    facts = facts[~facts["exceeds_prime_obligation"]]
    identified = facts[facts["evidence_grade"] == EvidenceGrade.VERIFIED_IDENTIFIER.value]
    in_headline = identified["name_agreement"].isin(
        ["agree", "renamed_no_other_parent", "renamed_owned"]
    )
    verified = identified[in_headline]
    name_conflicts = identified[~in_headline]
    renamed = verified[verified["name_agreement"] != "agree"]
    candidates = facts[facts["evidence_grade"] == EvidenceGrade.CANDIDATE_NAME.value]
    by_firm = verified.groupby("sbir_organization_id")["subaward_amount"].sum()

    def table(keys: list[str]) -> list[dict[str, object]]:
        grouped = verified.groupby(keys, dropna=False).agg(
            firms=("sbir_organization_id", "nunique"),
            facts=("subaward_fact_id", "size"),
            net_amount=("subaward_amount", "sum"),
        )
        return json.loads(grouped.reset_index().to_json(orient="records"))

    return {
        "epistemic_tier": EPISTEMIC_TIER,
        "citable": False,
        "registry_organizations": int(len(registry)),
        "name_agreement_threshold": NAME_AGREEMENT_THRESHOLD,
        "verified": {
            "firms": int(verified["sbir_organization_id"].nunique()),
            "facts": int(len(verified)),
            "net_amount": round(float(verified["subaward_amount"].sum()), 2),
            # Primes report some subawards as running totals and others as
            # increments, and no field says which. Summing all rows overcounts
            # running totals; the largest row per subaward undercounts
            # increments. Report both.
            "largest_row_per_subaward_amount": round(
                float(
                    verified.groupby(
                        ["sbir_organization_id", "prime_award_unique_key", "subaward_number"],
                        dropna=False,
                    )["subaward_amount"]
                    .max()
                    .sum()
                ),
                2,
            ),
            "concentration": _concentration(by_firm),
        },
        "renamed_firms_in_totals": {
            "rule": "names share a distinctive word or initials, or a hand-listed rename",
            **{
                cls: {
                    "firms": int(group["sbir_organization_id"].nunique()),
                    "facts": int(len(group)),
                    "net_amount": round(float(group["subaward_amount"].sum()), 2),
                    "top": json.loads(
                        group.groupby(["sbir_awardee_name", "subawardee_name"], dropna=False)[
                            "subaward_amount"
                        ]
                        .sum()
                        .nlargest(10)
                        .reset_index()
                        .to_json(orient="records")
                    ),
                }
                for cls, group in (
                    (cls, renamed[renamed["name_agreement"] == cls])
                    for cls in ("renamed_no_other_parent", "renamed_owned")
                )
            },
        },
        "identifier_matches_with_name_conflict_not_in_totals": {
            "firms": int(name_conflicts["sbir_organization_id"].nunique()),
            "facts": int(len(name_conflicts)),
            "net_amount": round(float(name_conflicts["subaward_amount"].sum()), 2),
            "top": json.loads(
                name_conflicts.groupby(["sbir_awardee_name", "subawardee_name"], dropna=False)[
                    "subaward_amount"
                ]
                .sum()
                .nlargest(20)
                .reset_index()
                .to_json(orient="records")
            ),
        },
        "name_candidates_not_in_totals": {
            "firms": int(candidates["sbir_organization_id"].nunique()),
            "facts": int(len(candidates)),
            "net_amount": round(float(candidates["subaward_amount"].sum()), 2),
        },
        "amount_equals_subaward_number_not_in_totals": {
            "facts": int(len(entry_errors)),
            "net_amount": round(float(entry_errors["subaward_amount"].sum()), 2),
            "rows": json.loads(
                entry_errors[
                    ["subawardee_name", "prime_name", "subaward_number", "subaward_amount"]
                ]
                .sort_values("subaward_amount", ascending=False)
                .to_json(orient="records")
            ),
        },
        "exceeds_prime_obligation_not_in_totals": {
            "facts": int(len(over_prime)),
            "net_amount": round(float(over_prime["subaward_amount"].sum()), 2),
            "facts_with_no_prime_obligation_to_test": no_obligation,
            "rows": json.loads(
                over_prime.assign(abs_amount=over_prime["subaward_amount"].abs())
                .nlargest(30, "abs_amount")[
                    [
                        "subawardee_name",
                        "prime_name",
                        "prime_award_piid",
                        "subaward_amount",
                        "prime_total_obligation",
                    ]
                ]
                .to_json(orient="records")
            ),
        },
        "largest_verified_facts_for_review": json.loads(
            verified.nlargest(15, "subaward_amount")[
                ["subawardee_name", "prime_name", "prime_award_piid", "subaward_amount"]
            ].to_json(orient="records")
        ),
        "smallest_verified_facts_for_review": json.loads(
            verified.nsmallest(15, "subaward_amount")[
                ["subawardee_name", "prime_name", "prime_award_piid", "subaward_amount"]
            ].to_json(orient="records")
        ),
        "by_fiscal_year": table(["fiscal_year"]),
        "by_instrument": table(["instrument"]),
        "by_awarding_agency": table(["awarding_agency"]),
    }


def fetch_prime_obligations(keys: list[str], cache_dir: Path, workers: int = 8) -> pd.Series:
    """Return each prime award's total obligation from USAspending, cached per award.

    A key that USAspending does not return (HTTP 404) maps to NaN. If any lookup
    still fails after retries, the run exits; rerunning fetches only the keys
    that have no cache file.
    """
    cache_dir.mkdir(parents=True, exist_ok=True)

    def cache_path(key: str) -> Path:
        return cache_dir / f"{hashlib.sha256(key.encode()).hexdigest()[:32]}.json"

    def fetch(client: httpx.Client, key: str) -> None:
        for attempt in range(4):
            try:
                response = client.get(USASPENDING_AWARD_URL.format(quote(key, safe="")))
                if response.status_code == 404:
                    payload: dict[str, object] = {}
                else:
                    response.raise_for_status()
                    payload = response.json()
                break
            except (httpx.HTTPError, ValueError):
                time.sleep(2**attempt)
        else:
            return
        record = {"key": key, "total_obligation": payload.get("total_obligation")}
        cache_path(key).write_text(json.dumps(record))

    missing = [key for key in keys if not cache_path(key).exists()]
    with httpx.Client(timeout=60) as client, ThreadPoolExecutor(workers) as pool:
        list(pool.map(lambda key: fetch(client, key), missing))

    failed = [key for key in keys if not cache_path(key).exists()]
    if failed:
        raise SystemExit(
            f"{len(failed)} prime award lookups failed (first: {failed[0]}). "
            "Rerun with the same --prime-cache to retry them."
        )
    obligations = {key: json.loads(cache_path(key).read_text())["total_obligation"] for key in keys}
    return pd.Series(obligations, dtype="float64")


def flag_exceeds_prime_obligation(facts: pd.DataFrame, obligations: pd.Series) -> pd.DataFrame:
    """Flag rows whose absolute amount is larger than the prime award's total obligation.

    A first-tier subaward is paid from its prime award, so a larger amount is
    likely an error. It can be real when the prime reports unfunded option value
    or reports an IDV-wide subaward against one task order. Rows whose prime award
    has no positive obligation on record are not flagged.
    """
    facts = facts.copy()
    facts["prime_total_obligation"] = facts["prime_award_unique_key"].map(obligations)
    known = facts["prime_total_obligation"] > 0
    facts["exceeds_prime_obligation"] = (
        known & (facts["subaward_amount"].abs() > facts["prime_total_obligation"])
    ).fillna(False)
    return facts


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--awards", type=Path, required=True)
    parser.add_argument("--subawards", type=Path, required=True, nargs="+")
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument(
        "--prime-cache",
        type=Path,
        help="Directory for cached USAspending prime award records. Without it, the "
        "prime-obligation check does not run.",
    )
    args = parser.parse_args(argv)

    awards = pd.read_csv(args.awards, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    registry = build_sbir_awardee_registry(awards.replace("", pd.NA))
    facts = _match(registry, args.subawards)
    if args.prime_cache:
        keys = sorted(facts["prime_award_unique_key"].dropna().unique())
        facts = flag_exceeds_prime_obligation(
            facts, fetch_prime_obligations(keys, args.prime_cache)
        )
    else:
        facts["prime_total_obligation"] = float("nan")
        facts["exceeds_prime_obligation"] = False
    summary = summarize(registry, facts)
    summary["prime_obligation_check"] = "run" if args.prime_cache else "not run"
    if not args.prime_cache:
        del summary["exceeds_prime_obligation_not_in_totals"]
    summary["inputs"] = {
        "awards": {"path": args.awards.name, "sha256": _sha256(args.awards), "rows": len(awards)},
        "subawards": [{"path": p.name, "sha256": _sha256(p)} for p in args.subawards],
    }
    if args.prime_cache:
        obligation = facts.drop_duplicates("prime_award_unique_key")["prime_total_obligation"]
        summary["inputs"]["prime_awards"] = {
            "source": USASPENDING_AWARD_URL,
            "awards": int(len(obligation)),
            "with_positive_obligation": int((obligation > 0).sum()),
        }
    summary["generated_at_utc"] = datetime.now(UTC).isoformat()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    facts.to_parquet(args.output_dir / "sbir_subaward_facts.parquet", index=False)
    (args.output_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    keys = (
        "verified",
        "identifier_matches_with_name_conflict_not_in_totals",
        "name_candidates_not_in_totals",
    )
    print(json.dumps({k: summary[k] for k in keys}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
