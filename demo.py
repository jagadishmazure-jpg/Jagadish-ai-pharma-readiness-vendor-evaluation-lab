"""Worked example: should NorthHarvest expand an evidence-assembly assistant?"""
import sys
sys.path.insert(0, "src")
from readiness_vendor.core import (ESTABLISH_ITEMS, FieldResult, Readiness,
    budget_hours_vs_weeks, decision_support, vendor_evaluation)

r = Readiness("deviation evidence assembly",
              {k: True for k in ESTABLISH_ITEMS if k != "performance_evidence"})
print("Readiness score:", r.score())
print("Not established:", r.missing())
try:
    r.expand()
except PermissionError as e:
    print("Expansion refused:", e)
for d in ("assemble_batch_history", "determine_root_cause", "release_batch"):
    print(decision_support(d))
fields = [FieldResult("batch_id", 200, 198, 2, 0),
          FieldResult("lot_id", 200, 190, 6, 4),
          FieldResult("hold_time", 200, 176, 10, 14),
          FieldResult("signature_date", 200, 196, 3, 1)]
print("Vendor evaluation:", vendor_evaluation(fields, prep_hours_before=6.0,
                                               prep_hours_after=1.5, review_hours=2.5))
print("Budget:", budget_hours_vs_weeks(work_hours=16.5, wait_days=25, review_hours=3.0))
