/-!
# Fit2Mix Ultra-Compact 2k-Parameter Forecaster Footprint Dominance Bound (arXiv:2612.04974)
Original paper: Xiang Ao, Fanda Fan, Jianfeng Zhan,
*Fit2Mix: Zero-Shot Time Series Forecasting with 2k Parameters*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Parameter-Compression Dominance proving that a compact forecaster `pSmall >= 1` compressed by factor `k >= 2` relative to a baseline `pBig = k * pSmall` strictly saves `pSmall < pBig ∧ pBig - pSmall = (k - 1) * pSmall`:
2. Zero-axiom `[]` `(pSmall = 2000, k = 1000)` Fit2Mix compression kernel.
-/

theorem fit2mix_2k_ts (pSmall k : Nat) (hP : 1 ≤ pSmall) (hK : 2 ≤ k) :
    pSmall < k * pSmall ∧ k * pSmall - pSmall = (k - 1) * pSmall := by
  have hLt : 1 * pSmall < k * pSmall := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  have hSub : k * pSmall = (k - 1) * pSmall + pSmall := by
    calc k * pSmall = ((k - 1) + 1) * pSmall := by rw [Nat.sub_add_cancel (by omega)]
      _ = (k - 1) * pSmall + 1 * pSmall := Nat.add_mul (k - 1) 1 pSmall
      _ = (k - 1) * pSmall + pSmall := by rw [Nat.one_mul]
  exact ⟨by simpa [Nat.one_mul] using hLt, by omega⟩

theorem fit2mix_kernel : 2000 < 1000 * 2000 ∧ 1000 * 2000 - 2000 = 999 * 2000 := by
  exact ⟨by decide, rfl⟩

#print axioms fit2mix_2k_ts
#print axioms fit2mix_kernel
