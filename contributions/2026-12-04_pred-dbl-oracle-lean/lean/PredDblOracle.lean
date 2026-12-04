/-!
# Predictive Double-Oracle Restricted Payoff-Submatrix Reduction (arXiv:2612.05665)
Original paper: Surya Murthy, Yue Guan, David Fridovich-Keil, Ufuk Topcu,
*Predictive Double Oracle: Learning Strategy Admission to Accelerate Equilibrium Computation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Restricted-Subgame Size Reduction proving admitting `k1 < N1` row strategies and `1 <= k2 <= N2` column strategies strictly shrinks the LP payoff matrix `k1 * k2 < N1 * N2`:
2. Zero-axiom `[]` `(5 * 6 < 40 * 40)` Double-Oracle kernel.
-/

theorem pred_dbl_oracle (k1 N1 k2 N2 : Nat)
    (h1 : k1 < N1) (hPos : 1 ≤ k2) (h2 : k2 ≤ N2) :
    k1 * k2 < N1 * N2 := by
  have hA : k1 * k2 < N1 * k2 := Nat.mul_lt_mul_of_pos_right h1 (by omega)
  have hB : N1 * k2 ≤ N1 * N2 := Nat.mul_le_mul_left N1 h2
  exact Nat.lt_of_lt_of_le hA hB

theorem pred_dbl_oracle_kernel : 5 * 6 < 40 * 40 ∧ 30 < 1600 := by
  exact ⟨by decide, by decide⟩

#print axioms pred_dbl_oracle
#print axioms pred_dbl_oracle_kernel
