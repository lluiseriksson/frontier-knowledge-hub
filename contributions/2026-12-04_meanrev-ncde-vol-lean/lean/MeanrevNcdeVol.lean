/-!
# Mean-Reverting Neural CDE Volatility Discrete Drift-Contraction Sandwich (arXiv:2612.05357)
Original paper: Sayan Dhana, Aryan Bhambub, Selvaraju Natarajana,
*Mean-Reverting Neural Controlled Stochastic Differential Equations for Financial Volatility Forecasting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Mean-Reversion Convex Sandwich proving that for mean-reversion rate `alpha <= den` and volatility above long-run mean `theta <= v`, one discrete Euler mean-reverting step `(den - alpha) * v + alpha * theta` stays monotonically trapped inside `[den * theta, den * v]`:
2. Zero-axiom `[]` `(alpha = 1, den = 4, theta = 40, v = 100)` mean-reverting kernel.
-/

theorem meanrev_ncde_vol (alpha den theta v : Nat)
    (hRate : alpha ≤ den) (hHi : theta ≤ v) :
    den * theta ≤ (den - alpha) * v + alpha * theta ∧
    (den - alpha) * v + alpha * theta ≤ den * v := by
  have hT : den * theta = (den - alpha) * theta + alpha * theta := by
    rw [← Nat.add_mul, Nat.sub_add_cancel hRate]
  have hV : den * v = (den - alpha) * v + alpha * v := by
    rw [← Nat.add_mul, Nat.sub_add_cancel hRate]
  have hL : (den - alpha) * theta ≤ (den - alpha) * v := Nat.mul_le_mul_left (den - alpha) hHi
  have hU : alpha * theta ≤ alpha * v := Nat.mul_le_mul_left alpha hHi
  exact ⟨by omega, by omega⟩

theorem meanrev_ncde_kernel :
    4 * 40 ≤ (4 - 1) * 100 + 1 * 40 ∧ (4 - 1) * 100 + 1 * 40 ≤ 4 * 100 := by
  exact ⟨by decide, by decide⟩

#print axioms meanrev_ncde_vol
#print axioms meanrev_ncde_kernel
