import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1]))
from checker import load, evaluate, check_claim

CASES = load()
METRICS, RESULTS = evaluate(CASES)
BY_ID = {r["claim_id"]: r for r in RESULTS}

def test_counts(): assert METRICS["cases"] == 18 and METRICS["claims"] == 54
def test_all_correct(): assert METRICS["checker_correct"] == 54
def test_no_unsupported_auto_accepted(): assert METRICS["unsupported_auto_accepted_after_checker"] == 0
def test_negation(): assert BY_ID["negation-wrong"]["verdict"] == "unsupported"
def test_rule_out(): assert BY_ID["rule_out-wrong"]["verdict"] == "unsupported"
def test_family_history(): assert BY_ID["family_history-wrong"]["verdict"] == "unsupported"
def test_superseded_date(): assert "field_mismatch:date" in BY_ID["amended_note-wrong"]["reasons"]
def test_duplicate_bill(): assert BY_ID["duplicate_bill-wrong"]["verdict"] == "unsupported"
def test_billing_amount_type(): assert BY_ID["billed_paid_lien-wrong"]["verdict"] == "unsupported"
def test_gap_vs_missing(): assert BY_ID["gap_missing-wrong"]["verdict"] == "unsupported"
def test_chronology_merge(): assert BY_ID["chronology_merge-wrong"]["verdict"] == "unsupported"
def test_chronology_split(): assert BY_ID["chronology_split-wrong"]["verdict"] == "unsupported"
def test_laterality(): assert "field_mismatch:laterality" in BY_ID["laterality-wrong"]["reasons"]
def test_wrong_span(): assert BY_ID["wrong_span-wrong"]["verdict"] == "unsupported"
def test_causation_span(): assert "citation_span_does_not_support_causation" in BY_ID["causation-wrong"]["reasons"]
def test_cross_case(): assert "cross_case_leakage" in BY_ID["cross_case-wrong"]["reasons"]
def test_abstention(): assert METRICS["abstention_correct"] == METRICS["abstention_total"]
def test_regression_diff(): 
    d = METRICS["regression_diff_vs_naive_citation_resolves"]
    assert d["fixed"] == 18 and d["newly_broken"] == 0
def test_synthetic_only():
    assert all(c["synthetic"] for c in CASES)

if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn(); print("PASS", name)
