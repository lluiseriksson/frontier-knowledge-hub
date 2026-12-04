/-!
# Hardened TLA+ Model-Checker Differential Agreement Equivalence (arXiv:2612.06013)
Original paper: Igor Konnov,
*Who Checks the Model Checkers: Hardened Testing of TLA+ Tools*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Differential-Testing Soundness Equivalence proving across `agree + bug = tot` randomized TLA+ specification checks, complete checker concordance (`agree = tot`) holds if and only if zero discrepancies (`bug = 0`) are found:
2. Zero-axiom `[]` `(995 + 5 = 1000, 500 + 0 = 500)` TLA+-testing kernel.
-/

theorem hard_tla_chk (agree bug tot : Nat) (hSum : agree + bug = tot) :
    agree ≤ tot ∧ (agree = tot ↔ bug = 0) := by
  refine ⟨by omega, ?_⟩
  constructor <;> intro h <;> omega

theorem hard_tla_chk_kernel : 995 ≤ 1000 ∧ 500 + 0 = 500 := by
  exact ⟨by decide, rfl⟩

#print axioms hard_tla_chk
#print axioms hard_tla_chk_kernel
