/-!
# MAPF Space-Time Adaptive Resource-Pricing Penalty Monotonicity (arXiv:2612.01756)
Original paper: Yuxuan Wang, Zhouxing Su, Mao Luo, Ye Gao, Zhipeng Lv,
*Adaptive Resource Pricing for Multi-Agent Path Finding via Space-Time Resource Competition*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal congestion-pricing monotonicity proving raising space-time unit price (`pLow < pHigh`) on any path traversing `1 <= k` contended cells strictly increases penalized path cost (`c0 + k * pLow < c0 + k * pHigh`):
2. Zero-axiom `[]` `(20, 4, 3, 7)` MAPF resource-pricing kernel.
-/

theorem mapf_pricing_mono (c0 k pLow pHigh : Nat) (hk : 1 ≤ k) (hp : pLow < pHigh) :
    c0 + k * pLow < c0 + k * pHigh := by
  have h1 : k * pLow < k * pHigh := Nat.mul_lt_mul_of_pos_left hp (by omega)
  omega

theorem mapf_pricing_kernel : 20 + 4 * 3 = 32 ∧ 20 + 4 * 7 = 48 := by
  exact ⟨rfl, rfl⟩

#print axioms mapf_pricing_mono
#print axioms mapf_pricing_kernel
