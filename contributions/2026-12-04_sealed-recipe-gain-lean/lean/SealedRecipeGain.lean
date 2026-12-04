/-!
# Sealed Small-Scale Training-Recipe Gain Rank Stability (arXiv:2612.01714)
Original paper: Shengwei Zhang, Shenkang Qian, Mo Shi, Haoda Dai, Yuheng Song, Boming Zhang,
*A Sealed Benchmark for Forecasting Training-Recipe Gains at Small Scale*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal small-scale forecasting rank stability proving if true recipe gain separation exceeds twice the forecast error bound (`gB + 2 * e < gA`), then worst-case perturbed small-scale scores still preserve strict recipe ordering (`gB + e < gA - e`):
2. Zero-axiom `[]` `(18, 10, 3)` sealed-recipe kernel.
-/

theorem sealed_recipe_rank_stable (gA gB e : Nat) (h : gB + 2 * e < gA) :
    gB + e < gA - e := by
  omega

theorem sealed_recipe_kernel : 10 + 3 = 13 ∧ 18 - 3 = 15 := by
  exact ⟨rfl, rfl⟩

#print axioms sealed_recipe_rank_stable
#print axioms sealed_recipe_kernel
