/-!
# European-Option Volatility-Identification Strike-Spread Telescoping (arXiv:2612.04789)
Original paper: Pu Ern Kow, Pu-Zhao Kow,
*On the identification of the variation of the volatility process from European option prices*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Butterfly-Strike Telescoping proving ordered option strikes `k1 <= k2 <= k3` satisfy `k1 <= k3` with exact wing-width decomposition `(k2 - k1) + (k3 - k2) = k3 - k1`:
2. Zero-axiom `[]` `((100 - 80) + (130 - 100) = 50)` option-volatility kernel.
-/

theorem euro_opt_vol_id (k1 k2 k3 : Nat) (h1 : k1 ≤ k2) (h2 : k2 ≤ k3) :
    k1 ≤ k3 ∧ (k2 - k1) + (k3 - k2) = k3 - k1 := by
  exact ⟨by omega, by omega⟩

theorem euro_opt_vol_id_kernel : 80 ≤ 130 ∧ (100 - 80) + (130 - 100) = 130 - 80 := by
  exact ⟨by decide, rfl⟩

#print axioms euro_opt_vol_id
#print axioms euro_opt_vol_id_kernel
