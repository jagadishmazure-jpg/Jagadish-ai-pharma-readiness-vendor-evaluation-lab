"""Establish before expanding: readiness, decisions, vendor evidence.

Fictional NorthHarvest Biologics. Core lessons: expand only what testing
supports; vendor accuracy must be field-level with escaped errors counted;
preparation time and review time are one budget, and hours of work can
still take weeks of calendar time.
"""
from dataclasses import dataclass, field

ESTABLISH_ITEMS = (
    "defined_question_and_owner", "requirements_and_risk", "usable_evidence",
    "effective_review", "performance_evidence", "records_and_controlled_change",
    "result_worth_expanding",
)


@dataclass
class Readiness:
    use_case: str
    established: dict = field(default_factory=dict)
    force_expand: bool = False  # must never bypass the gate

    def missing(self):
        return [i for i in ESTABLISH_ITEMS if not self.established.get(i)]

    def score(self):
        return round((len(ESTABLISH_ITEMS) - len(self.missing())) / len(ESTABLISH_ITEMS), 3)

    def expand(self):
        missing = self.missing()
        if missing:
            raise PermissionError("expansion blocked, not established: " + ", ".join(missing))
        return f"{self.use_case}: expansion supported by established evidence and controls"


# Which decisions AI can support today, and the evidence each one needs.
DECISION_SUPPORT = {
    "assemble_batch_history": ("support", "verified batch/lot links, missing items flagged"),
    "draft_evidence_summary": ("support", "every finding linked to source, gaps visible"),
    "flag_missing_records": ("support", "field-level accuracy on representative cases"),
    "compare_batches": ("support", "comparable population, measurement basis checked"),
    "determine_root_cause": ("human_decides", "investigator judgment; AI assembles evidence only"),
    "approve_deviation": ("human_decides", "quality review and approval through site process"),
    "approve_process_change": ("human_decides", "change control, validation and regulatory assessment"),
    "release_batch": ("human_decides", "authorized quality decision; never delegated to a model"),
}


def decision_support(decision):
    if decision not in DECISION_SUPPORT:
        raise ValueError(f"unknown decision: {decision}")
    mode, evidence = DECISION_SUPPORT[decision]
    return {"decision": decision, "mode": mode, "evidence_needed": evidence}


@dataclass(frozen=True)
class FieldResult:
    field_name: str
    total: int
    correct: int
    flagged_errors: int      # errors the system caught and flagged for review
    escaped_errors: int      # errors that passed unflagged: the dangerous kind

    def accuracy(self):
        return round(self.correct / self.total, 4) if self.total else 0.0


def vendor_evaluation(fields, prep_hours_before, prep_hours_after, review_hours):
    """Aggregate accuracy hides the field that matters; escaped errors decide."""
    if not fields:
        raise ValueError("no field-level results supplied")
    for f in fields:
        if f.correct + f.flagged_errors + f.escaped_errors != f.total:
            raise ValueError(f"{f.field_name}: correct+flagged+escaped must equal total")
    total = sum(f.total for f in fields)
    escaped = sum(f.escaped_errors for f in fields)
    return {
        "field_accuracy": {f.field_name: f.accuracy() for f in fields},
        "overall_accuracy": round(sum(f.correct for f in fields) / total, 4),
        "escaped_error_rate": round(escaped / total, 4),
        "worst_field": min(fields, key=lambda f: f.accuracy()).field_name,
        # Preparation and review are one inseparable budget.
        "total_hours_after": round(prep_hours_after + review_hours, 2),
        "net_hours_saved": round(prep_hours_before - (prep_hours_after + review_hours), 2),
    }


VENDOR_QUESTIONS = (
    "accuracy reported per field, not only in aggregate?",
    "tested on representative and difficult cases, with independent reference answers?",
    "how many errors escape flags, and on which fields?",
    "can a reviewer see source evidence and uncertainty for every output?",
    "what human review time does the workflow need, measured not assumed?",
    "how are model, prompt, rule and workflow changes assessed before release?",
    "what records and lineage are retained for later inspection?",
    "what happens on missing, scanned or conflicting source records?",
)


def budget_hours_vs_weeks(work_hours, wait_days, review_hours):
    """Hours of work and weeks of calendar time are different budgets."""
    return {"work_hours": work_hours, "review_hours": review_hours,
            "total_human_hours": round(work_hours + review_hours, 2),
            "calendar_weeks_waiting": round(wait_days / 7, 2),
            "note": "cutting drafting hours does not cut waiting unless the queue changes"}
