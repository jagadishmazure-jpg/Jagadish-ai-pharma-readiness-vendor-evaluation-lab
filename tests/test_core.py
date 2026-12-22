import pytest
from readiness_vendor.core import (ESTABLISH_ITEMS, VENDOR_QUESTIONS, FieldResult,
    Readiness, budget_hours_vs_weeks, decision_support, vendor_evaluation)

def test_missing_lists_unestablished():
    r = Readiness("x", {"defined_question_and_owner": True})
    assert len(r.missing()) == len(ESTABLISH_ITEMS) - 1

def test_score_full_and_empty():
    assert Readiness("x", {k: True for k in ESTABLISH_ITEMS}).score() == 1.0
    assert Readiness("x", {}).score() == 0.0

def test_expand_blocked_when_not_established():
    with pytest.raises(PermissionError):
        Readiness("x", {}).expand()

def test_force_expand_cannot_bypass():
    with pytest.raises(PermissionError):
        Readiness("x", {}, force_expand=True).expand()

def test_expand_allowed_when_established():
    assert "supported" in Readiness("x", {k: True for k in ESTABLISH_ITEMS}).expand()

def test_false_value_counts_as_missing():
    r = Readiness("x", {k: True for k in ESTABLISH_ITEMS})
    r.established["effective_review"] = False
    assert r.missing() == ["effective_review"]

def test_support_decisions():
    for d in ("assemble_batch_history", "draft_evidence_summary",
              "flag_missing_records", "compare_batches"):
        assert decision_support(d)["mode"] == "support"

def test_human_decisions():
    for d in ("determine_root_cause", "approve_deviation",
              "approve_process_change", "release_batch"):
        assert decision_support(d)["mode"] == "human_decides"

def test_every_decision_names_evidence():
    for d in ("assemble_batch_history", "release_batch"):
        assert decision_support(d)["evidence_needed"]

def test_unknown_decision_rejected():
    with pytest.raises(ValueError):
        decision_support("run_the_plant")

def fields():
    return [FieldResult("batch_id", 200, 198, 2, 0),
            FieldResult("hold_time", 200, 176, 10, 14)]

def test_field_accuracy():
    assert fields()[1].accuracy() == 0.88

def test_vendor_evaluation_escaped_rate():
    ev = vendor_evaluation(fields(), 6.0, 1.5, 2.5)
    assert ev["escaped_error_rate"] == pytest.approx(14 / 400)

def test_worst_field_named():
    assert vendor_evaluation(fields(), 6, 1, 1)["worst_field"] == "hold_time"

def test_preparation_and_review_inseparable():
    ev = vendor_evaluation(fields(), prep_hours_before=6.0, prep_hours_after=1.0,
                           review_hours=5.5)
    assert ev["net_hours_saved"] == -0.5  # faster drafting, slower overall

def test_inconsistent_counts_rejected():
    with pytest.raises(ValueError):
        vendor_evaluation([FieldResult("a", 100, 90, 5, 1)], 6, 2, 2)

def test_empty_fields_rejected():
    with pytest.raises(ValueError):
        vendor_evaluation([], 6, 2, 2)

def test_vendor_questions_cover_review_and_change():
    text = " ".join(VENDOR_QUESTIONS)
    assert "per field" in text and "escape" in text and "review" in text

def test_budget_hours_vs_weeks():
    b = budget_hours_vs_weeks(16.5, 25, 3.0)
    assert b["total_human_hours"] == 19.5
    assert b["calendar_weeks_waiting"] == pytest.approx(3.57, abs=0.01)

def test_budget_note_present():
    assert "waiting" in budget_hours_vs_weeks(1, 7, 1)["note"]
