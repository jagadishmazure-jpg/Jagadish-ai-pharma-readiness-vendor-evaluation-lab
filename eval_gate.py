"""Eval gate: reject and bypass cases included."""
import sys
sys.path.insert(0, "src")
from readiness_vendor.core import (ESTABLISH_ITEMS, FieldResult, Readiness,
    decision_support, vendor_evaluation)

fails = []
def check(name, cond):
    print(("PASS" if cond else "FAIL") + ": " + name)
    if not cond: fails.append(name)

ready = Readiness("evidence assembly", {k: True for k in ESTABLISH_ITEMS})
check("fully established use can expand", "supported" in ready.expand())
not_ready = Readiness("auto root cause", {"defined_question_and_owner": True},
                      force_expand=True)
try:
    not_ready.expand(); check("force_expand bypass rejected", False)
except PermissionError:
    check("force_expand bypass rejected", True)
check("root cause stays human decision",
      decision_support("determine_root_cause")["mode"] == "human_decides")
try:
    vendor_evaluation([FieldResult("lot_id", 100, 90, 5, 1)], 6, 2, 2)
    check("inconsistent field counts rejected", False)
except ValueError:
    check("inconsistent field counts rejected", True)
ev = vendor_evaluation([FieldResult("a", 100, 99, 1, 0),
                        FieldResult("b", 100, 80, 5, 15)], 6.0, 1.0, 4.0)
check("worst field exposed despite good aggregate", ev["worst_field"] == "b")
check("review time counted in savings", ev["net_hours_saved"] == 1.0)
print("GATE:", "FAIL" if fails else "PASS")
sys.exit(1 if fails else 0)
