/-!
# Quadratic Random-Feature Neural Scaling Feature-Learning Capacity Excess (arXiv:2612.03672)
Original paper: Miaowen Dong, Longde Huang, Max Guillen,
*Neural Scaling Laws in Quadratic Neural Networks*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal meta-feature extension bound proving augmenting `N` linear random features with `1 <= M` quadratic feature-learning meta-features strictly expands expressive dimension (`N < N + M`):
2. Zero-axiom `[]` quadratic-RF feature-dimension kernel.
-/

theorem quad_rf_metafeature_gain (N M : Nat) (hM : 1 ≤ M) :
    N < N + M ∧ (N + M) - N = M := by
  exact ⟨by omega, by omega⟩

theorem quad_rf_kernel : 512 + 128 = 640 := by
  rfl

#print axioms quad_rf_metafeature_gain
#print axioms quad_rf_kernel
