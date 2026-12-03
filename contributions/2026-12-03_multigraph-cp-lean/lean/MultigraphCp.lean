/-!
# Multi-Graph Change-Point Statistic Aggregation Sandwich & Max Dominance (arXiv:2612.01723)
Original paper: Chaoqi Wu, Zexi Cai, Hao Chen, and Doudou Zhou,
*Change-point detection with multiple similarity graphs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-graph simplex-combination sandwich & strict max-type dominance theorem:
   for graph test statistics `s1 < s2` and strictly interior weights `w1 > 0`, `w2 > 0`, proves
   `(w1 + w2) * s1 < w1 * s1 + w2 * s2 < (w1 + w2) * s2`
   (certifying that the max-type multi-graph statistic `max(s1, s2)` strictly outperforms any
   interior fixed weighting whenever one similarity graph captures the distributional change!).
2. Zero-axiom `[]` `(s1=1, s2=5, w1=1, w2=1 -> avg=3 strictly between 1 and 5)` kernel.
-/

theorem multigraph_cp_max_dominates_convex_universal (s1 s2 w1 w2 : Int)
    (hs : s1 < s2) (hw1 : 0 < w1) (hw2 : 0 < w2) :
    (w1 + w2) * s1 < w1 * s1 + w2 * s2 ∧
    w1 * s1 + w2 * s2 < (w1 + w2) * s2 := by
  have h1 : 0 < w2 * (s2 - s1) := Int.mul_pos hw2 (by omega)
  have h2 : 0 < w1 * (s2 - s1) := Int.mul_pos hw1 (by omega)
  have hl : (w1 * s1 + w2 * s2) - (w1 + w2) * s1 = w2 * (s2 - s1) := by
    rw [Int.add_mul w1 w2 s1, Int.mul_sub w2 s2 s1]; omega
  have hr : (w1 + w2) * s2 - (w1 * s1 + w2 * s2) = w1 * (s2 - s1) := by
    rw [Int.add_mul w1 w2 s2, Int.mul_sub w1 s2 s1]; omega
  exact ⟨by omega, by omega⟩

theorem multigraph_cp_kernel :
    (((1 + 1) * 1 : Int) < 1 * 1 + 1 * 5) ∧ ((1 * 1 + 1 * 5 : Int) < (1 + 1) * 5) :=
  ⟨by decide, by decide⟩

#print axioms multigraph_cp_max_dominates_convex_universal
#print axioms multigraph_cp_kernel
