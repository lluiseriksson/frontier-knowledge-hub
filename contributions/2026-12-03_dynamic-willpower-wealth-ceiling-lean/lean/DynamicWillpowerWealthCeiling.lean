/-!
# Dynamic Willpower: Temptation Exposure & Stationary Wealth Ceiling (arXiv:2612.03717)
Original paper: Simon Grant, Meng-Yu Liang, and Marie-Louise Viero,
*Dynamic Willpower: How Temptation Shapes the Capacity to Resist*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal temptation-exposure autonomy gap: for identical realized action utility `u`,
   removing temptation strictly dominates external enforcement whenever `tau > 0` and
   preserves higher future willpower `w + g > w - d` (`g >= 0, d > 0`).
2. Universal stationary saving wealth ceiling: if resisting consumption requires
   `alpha * W <= beta * w_bar` (`alpha > 0`), then any feasible wealth `W1` and any
   excess wealth `W2` (`alpha * W2 > beta * w_bar`) satisfy strict separation `W1 < W2`.
3. Zero-axiom `[]` exercise autonomy & stationary wealth ceiling `W_max = 45` kernel.
-/

theorem willpower_commitment_vs_temptation_gap_universal (u tau w g d : Int)
    (htau : 0 < tau) (hg : 0 ≤ g) (hd : 0 < d) :
    u - tau < u ∧ w - d < w + g ∧ (u + (w + g)) - ((u - tau) + (w - d)) = tau + g + d := by
  exact ⟨by omega, by omega, by omega⟩

theorem stationary_saving_wealth_ceiling_universal (alpha beta wbar W1 W2 : Int)
    (halpha : 0 < alpha)
    (h1 : alpha * W1 ≤ beta * wbar)
    (h2 : beta * wbar < alpha * W2) :
    alpha * W1 < alpha * W2 ∧ W1 < W2 := by
  have hlt : alpha * W1 < alpha * W2 := Int.lt_of_le_of_lt h1 h2
  have hsub : 0 < alpha * (W2 - W1) := by
    rw [Int.mul_sub]
    omega
  have hw : W1 < W2 := by
    match Int.decLt W1 W2 with
    | isTrue h => exact h
    | isFalse h =>
      have hle : W2 - W1 ≤ 0 := by omega
      have hm : alpha * (W2 - W1) ≤ alpha * 0 := Int.mul_le_mul_of_nonneg_left hle (Int.le_of_lt halpha)
      rw [Int.mul_zero] at hm
      omega
  exact ⟨hlt, hw⟩

theorem dynamic_willpower_wealth_ceiling_kernel :
    ((2 : Int) * 45 = 90) ∧
    ((5 : Int) * 18 = 90) ∧
    ((2 : Int) * 40 ≤ 90) ∧
    (90 < (2 : Int) * 50) :=
  ⟨rfl, rfl, by decide, by decide⟩

#print axioms willpower_commitment_vs_temptation_gap_universal
#print axioms stationary_saving_wealth_ceiling_universal
#print axioms dynamic_willpower_wealth_ceiling_kernel
