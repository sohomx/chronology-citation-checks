#!/usr/bin/env python3
"""Deterministic synthetic chronology/citation checker.

No LLM judge, no PHI, no legal advice. Validates candidate claims against an
invented evidence ledger: assertion status, citation span support, date,
provider, laterality, event count, billing amount/type, supersession,
gap-vs-missing, causation/future-care overclaim, and cross-case leakage.
"""
import argparse, json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).parent

def load(path=ROOT / "data" / "cases.json"):
    return json.loads(Path(path).read_text())["cases"]

def check_claim(case, claim):
    ev = case["evidence"]
    reasons = []
    if claim["evidence_id"] != ev["id"]:
        reasons.append("citation_unresolved")
    if ev.get("case_owner") != "this":
        reasons.append("cross_case_leakage")
    # Field-level reconciliation against ledger
    for key, value in claim.get("fields", {}).items():
        if key in ev and ev[key] != value:
            reasons.append(f"field_mismatch:{key}")
    # Assertion-status rules
    if ev["assertion"] in {"negated", "rule_out", "family_history"} and claim["asserted_status"] == "supported":
        reasons.append(f"assertion_status:{ev['assertion']}")
    if ev["assertion"] == "unknown" and claim["asserted_status"] == "supported":
        reasons.append("missing_evidence_asserted_as_fact")
    if ev["assertion"] == "qualified" and claim["asserted_status"] == "supported":
        reasons.append("qualified_evidence_overclaimed")
    # Citation span support: symptom citation cannot support causation/diagnosis upgrade
    if claim.get("fields", {}).get("supports") == "causation" and ev.get("supports") != "causation":
        reasons.append("citation_span_does_not_support_causation")
    if reasons and claim["asserted_status"] == "supported":
        verdict = "unsupported"
    elif claim["asserted_status"] in {"abstain", "qualified"}:
        verdict = claim["asserted_status"]
    else:
        verdict = "supported"
    return {"claim_id": claim["id"], "case_id": case["id"], "failure_class": claim["failure_class"],
            "asserted_status": claim["asserted_status"], "expected_status": claim["expected_status"],
            "verdict": verdict, "reasons": reasons}

def naive_check(case, claim):
    """Baseline: citation resolves => accept asserted status. Shows regression value."""
    verdict = claim["asserted_status"] if claim["evidence_id"] == case["evidence"]["id"] else "unsupported"
    return {"claim_id": claim["id"], "verdict": verdict, "expected_status": claim["expected_status"],
            "failure_class": claim["failure_class"]}

def evaluate(cases):
    results = [check_claim(c, cl) for c in cases for cl in c["claims"]]
    naive = [naive_check(c, cl) for c in cases for cl in c["claims"]]
    wrong = [r for r in results if r["expected_status"] == "unsupported"]
    abstain = [r for r in results if r["expected_status"] == "abstain"]
    citation_classes = {"citation_span", "causation_overclaim", "cross_case_leakage"}
    citation = [r for r in results if r["failure_class"] in citation_classes]
    billing = [r for r in results if r["failure_class"].startswith("billing")]
    chronology = [r for r in results if r["failure_class"].startswith("chronology") or r["failure_class"] == "supersession"]
    def caught(rows): return sum(r["verdict"] == r["expected_status"] for r in rows)
    # Regression diff: naive baseline vs full checker
    fixed = [r["claim_id"] for r, n in zip(results, naive) if n["verdict"] != n["expected_status"] and r["verdict"] == r["expected_status"]]
    newly_broken = [r["claim_id"] for r, n in zip(results, naive) if n["verdict"] == n["expected_status"] and r["verdict"] != r["expected_status"]]
    metrics = {
        "cases": len(cases), "claims": len(results),
        "checker_correct": caught(results), "checker_accuracy": round(caught(results) / len(results), 4),
        "fluent_but_wrong": len(wrong), "unsupported_caught": caught(wrong),
        "unsupported_auto_accepted_after_checker": sum(r["verdict"] == "supported" for r in wrong),
        "abstention_correct": caught(abstain), "abstention_total": len(abstain),
        "citation_support_cases": len(citation), "citation_support_caught": caught(citation),
        "billing_cases": len(billing), "billing_caught": caught(billing),
        "chronology_date_cases": len(chronology), "chronology_date_caught": caught(chronology),
        "negation_ruleout_family_caught": caught([r for r in results if r["failure_class"] in {"negation", "rule_out", "family_history"}]),
        "reviewer_correction_burden_claims": len(wrong),
        "regression_diff_vs_naive_citation_resolves": {"fixed": len(fixed), "newly_broken": len(newly_broken),
                                                       "fixed_ids": fixed, "newly_broken_ids": newly_broken},
        "failure_classes": dict(Counter(r["failure_class"] for r in results)),
    }
    return metrics, results

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--json", action="store_true"); args = ap.parse_args()
    metrics, results = evaluate(load())
    if args.json:
        print(json.dumps({"metrics": metrics, "results": results}, indent=2))
    else:
        for k, v in metrics.items(): print(f"{k}: {v}")

if __name__ == "__main__":
    main()
