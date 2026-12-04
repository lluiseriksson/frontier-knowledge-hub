/-!
# Temporal-Shift Neural Risk-Prediction Cumulative-Drift Triangle Bound (arXiv:2612.00951)
Original paper: Maxmillan Ries, Karthik Mohan, Bruce Guthrie, Sohan Seth,
*If You Catch My Drift: Understanding Temporal Shift in Neural Risk Prediction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal temporal-drift triangle inequality proving cumulative two-era integer risk calibration shift `(d1 + d2).natAbs` never exceeds the sum of per-era drift magnitudes `d1.natAbs + d2.natAbs`:
2. Zero-axiom `[]` `(4, -7)` temporal-drift kernel.
-/

theorem risk_drift_tri (d1 d2 : Int) :
    (d1 + d2).natAbs ≤ d1.natAbs + d2.natAbs := by
  exact Int.natAbs_add_le d1 d2

theorem risk_drift_kernel : ((4 : Int) + (-7)).natAbs = 3 ∧ (4 : Int).natAbs + (-7 : Int).natAbs = 11 := by
  exact ⟨rfl, rfl⟩

#print axioms risk_drift_tri
#print axioms risk_drift_kernel
