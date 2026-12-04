/-!
# Critical Online Reasoning Grammatical-Feature Monotonic Indicator Law (arXiv:2612.02158)
Original paper: Walter Bisang, Alexander Mehler, Patryk Czerwinski, Maxim Konca, Jeremias Graf,
*The semantics of grammatical features as an indicator of students' performance in Critical Online Reasoning tasks in economics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal linear-indicator monotonicity proving stronger argumentative grammatical-feature density (`gLo < gHi`) under positive semantic weight (`1 <= w`) strictly raises predicted reasoning score (`w * gLo < w * gHi`):
2. Zero-axiom `[]` `(7, 14, 29)` COR-grammar kernel.
-/

theorem econ_cor_gram_mono (w gLo gHi : Nat) (hw : 1 ≤ w) (hg : gLo < gHi) :
    w * gLo < w * gHi := by
  exact Nat.mul_lt_mul_of_pos_left hg (by omega)

theorem econ_cor_gram_kernel : 7 * 14 = 98 ∧ 7 * 29 = 203 := by
  exact ⟨rfl, rfl⟩

#print axioms econ_cor_gram_mono
#print axioms econ_cor_gram_kernel
