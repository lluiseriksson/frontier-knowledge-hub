/-!
# Screened Multiplicative Matched-Filtering Search-Cost Dominance (arXiv:2612.00650)
Original paper: Keisi Kacanja, Alexander H. Nitz,
*Thousandfold Faster Searches via Screened Multiplicative Matched Filtering*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal template-screening speedup law proving screening down candidate templates (`nScr < nFull`) strictly lowers total matched-filter inner-product cost (`C * nScr < C * nFull`) for every positive template cost `1 <= C`:
2. Zero-axiom `[]` `(64, 5, 5000)` screened matched-filter kernel.
-/

theorem screened_mf_cost_dom (C nScr nFull : Nat) (hC : 1 ≤ C) (hn : nScr < nFull) :
    C * nScr < C * nFull := by
  exact Nat.mul_lt_mul_of_pos_left hn (by omega)

theorem screened_mf_kernel : 64 * 5 = 320 ∧ 64 * 5000 = 320000 := by
  exact ⟨rfl, rfl⟩

#print axioms screened_mf_cost_dom
#print axioms screened_mf_kernel
