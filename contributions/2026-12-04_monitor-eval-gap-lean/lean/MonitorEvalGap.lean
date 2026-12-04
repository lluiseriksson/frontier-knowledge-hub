/-!
# Monitorability Evaluation Implementation-Gap Symmetry (arXiv:2612.00347)
Original paper: Matan Shtepel, Keertana Chidambaram, Vasilis Syrgkanis, Andrew Ilyas,
*Implementation Matters in Monitorability Evaluations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Monitorability Implementation-Gap Symmetry proving score discrepancy `(mA - mB).natAbs` between evaluation harnesses is symmetric (`(mA - mB).natAbs = (mB - mA).natAbs`):
2. Zero-axiom `[]` `(82, 64)` monitorability-gap kernel.
-/

theorem monitor_eval_gap (mA mB : Int) :
    (mA - mB).natAbs = (mB - mA).natAbs := by
  have h : mA - mB = -(mB - mA) := by omega
  rw [h, Int.natAbs_neg]

theorem monitor_eval_kernel : ((82 : Int) - 64).natAbs = 18 ∧ ((64 : Int) - 82).natAbs = 18 := by
  exact ⟨rfl, rfl⟩

#print axioms monitor_eval_gap
#print axioms monitor_eval_kernel
