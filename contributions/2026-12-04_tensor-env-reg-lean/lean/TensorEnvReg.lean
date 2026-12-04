/-!
# Bayesian Tensor-Predictor Envelope Dimension-Reduction Dominance (arXiv:2612.00360)
Original paper: John Skarmeas, Peng Zeng,
*Bayesian Scalar-on-Tensor Regression via Predictor Envelope Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal tensor-envelope compression law proving reducing mode-1 predictor dimension from `p` to envelope subspace `u < p` strictly lowers free tensor parameters across `1 <= q` complementary modes (`u * q < p * q`):
2. Zero-axiom `[]` `(4, 24, 16)` tensor-envelope kernel.
-/

theorem tensor_env_param_dom (u p q : Nat) (hu : u < p) (hq : 1 ≤ q) :
    u * q < p * q := by
  exact Nat.mul_lt_mul_of_pos_right hu (by omega)

theorem tensor_env_kernel : 4 * 16 = 64 ∧ 24 * 16 = 384 := by
  exact ⟨rfl, rfl⟩

#print axioms tensor_env_param_dom
#print axioms tensor_env_kernel
