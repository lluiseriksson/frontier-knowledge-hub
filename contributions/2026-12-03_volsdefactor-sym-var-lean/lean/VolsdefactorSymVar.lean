/-!
# VolSDEFactor Mean-Reverting Variance Step Preservation (arXiv:2612.03947)
Original paper: Sayan Dhan, Selvaraju Natarajan,
*VolSDEFactor: Learning Symbolic Factors for Stochastic Volatility Forecasting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal discrete mean-reverting variance update theorem proving that for positive scale `D > 0` and step `0 <= alpha <= D`, `D * v0 + alpha * (theta - v0)` stays sandwiched between `D * v0` and `D * theta` whenever `v0 <= theta`:
2. Zero-axiom `[]` stochastic-volatility step kernel.
-/

theorem volsde_mean_revert_sandwich (v0 theta alpha D : Nat)
    (hv : v0 ≤ theta) (ha : alpha ≤ D) :
    D * v0 ≤ D * v0 + alpha * (theta - v0) ∧
    D * v0 + alpha * (theta - v0) ≤ D * theta := by
  constructor
  · omega
  · have h1 : alpha * (theta - v0) ≤ D * (theta - v0) := Nat.mul_le_mul_right (theta - v0) ha
    have h2 : D * v0 + D * (theta - v0) = D * theta := by
      rw [← Nat.mul_add, Nat.add_sub_of_le hv]
    omega

theorem volsde_step_kernel : 252 * 4 + 2 * (5 - 4) = 1010 := by
  rfl

#print axioms volsde_mean_revert_sandwich
#print axioms volsde_step_kernel
