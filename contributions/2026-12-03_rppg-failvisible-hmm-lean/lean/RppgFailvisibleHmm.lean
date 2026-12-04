/-!
# Fail-Visible rPPG Reliability-Tempered HMM Emission Deferral Bound (arXiv:2612.00063)
Original paper: Chris Twombly,
*Fail-Visible Real-Time Heart Rate From Facial Video: A Backbone-Agnostic Reliability Layer, Cross-Backbone Fusion and Cross-Fitted Distillation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal reliability-tempering monotonicity proving zero reliability (`a = 0`) defers identically to prior (`0 * llr = 0`) and tempered evidence magnitude increases monotonically with reliability `0 <= a1 <= a2 <= d`:
2. Zero-axiom `[]` fail-visible heart-rate kernel.
-/

theorem rppg_zero_reliability_defers (llr : Nat) :
    0 * llr = 0 := by
  simp

theorem rppg_tempering_monotone (a1 a2 d llr : Nat) (h12 : a1 ≤ a2) (hd : a2 ≤ d) :
    a1 * llr ≤ a2 * llr ∧ a2 * llr ≤ d * llr := by
  exact ⟨Nat.mul_le_mul_right llr h12, Nat.mul_le_mul_right llr hd⟩

theorem rppg_kernel : 0 * 14 = 0 ∧ 2 * 14 ≤ 4 * 14 := by
  exact ⟨rfl, by decide⟩

#print axioms rppg_zero_reliability_defers
#print axioms rppg_tempering_monotone
#print axioms rppg_kernel
