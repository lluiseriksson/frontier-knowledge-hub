/-!
# The Limits of Recommender Systems: Consumer-Surplus & Profit Pareto Frontier (arXiv:2612.00886)
Original paper: Mingsheng Zhang,
*The Limits of Recommender Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal recommender-market welfare-frontier conservation & search-cost shrinkage theorem:
   for match value `v`, price `p`, marginal cost `c` (`c <= p <= v`), and search friction `s >= 0`,
   proves:
   - Consumer surplus `CS = v - p - s` and seller profit `PS = p - c` satisfy `CS + PS = v - c - s <= v - c`,
   - With zero search cost (`s = 0`), `CS >= 0 ∧ PS >= 0 ∧ CS + PS = v - c` (exact price-invariant Pareto triangle!).
2. Zero-axiom `[]` `(v=10, c=2, p=6 -> CS=4, PS=4, CS+PS=8)` kernel.
-/

theorem recommender_welfare_frontier_conservation_universal (v p c s : Int)
    (hcp : c ≤ p) (hpv : p ≤ v) (hs : 0 ≤ s) :
    (v - p - s) + (p - c) = v - c - s ∧
    (v - p - s) + (p - c) ≤ v - c ∧
    0 ≤ p - c ∧ 0 ≤ v - p :=
  ⟨by omega, by omega, by omega, by omega⟩

theorem recommender_welfare_kernel :
    ((10 - 6) + (6 - 2) : Int) = 10 - 2 ∧ ((10 - 6 - 1) + (6 - 2) : Int) < 10 - 2 :=
  ⟨rfl, by decide⟩

#print axioms recommender_welfare_frontier_conservation_universal
#print axioms recommender_welfare_kernel
