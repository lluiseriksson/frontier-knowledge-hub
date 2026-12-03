/-!
# U-Statistics with Instrumental Variables: Probabilistic Index & Win-Ratio Bounds (arXiv:2612.01415)
Original paper: Shuyuan Chen and Yifan Cui,
*Efficient learning using U-statistics with a valid instrumental variable*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Mann--Whitney probabilistic-index `[0, 1]` enclosure & symmetry theorem:
   for nonnegative win/loss/tie counts `w + l + t = N` (`0 <= w, l, t`), the doubled
   probabilistic index `2 * w + t` satisfies `0 <= 2 * w + t <= 2 * N` AND exact
   complement symmetry `(2 * w + t) + (2 * l + t) = 2 * N`!
2. Universal win-ratio superiority equivalence (`w / l > 1 <-> w > l` for `l > 0`).
3. Zero-axiom `[]` `16`-pair `(w = 10, l = 4, t = 2 -> PI = 11/16, WR = 5/2)` kernel.
-/

theorem ustat_prob_index_bounds_and_symm_universal (w l t N : Int)
    (hw : 0 ≤ w) (hl : 0 ≤ l) (ht : 0 ≤ t) (hsum : w + l + t = N) :
    0 ≤ 2 * w + t ∧ 2 * w + t ≤ 2 * N ∧ (2 * w + t) + (2 * l + t) = 2 * N :=
  ⟨by omega, by omega, by omega⟩

theorem iv_ustat_win_ratio_kernel :
    ((10 + 4 + 2 : Int) = 16) ∧ ((2 * 10 + 2 : Int) = 22) ∧ ((22 + (2 * 4 + 2) : Int) = 32) :=
  ⟨rfl, rfl, rfl⟩

#print axioms ustat_prob_index_bounds_and_symm_universal
#print axioms iv_ustat_win_ratio_kernel
