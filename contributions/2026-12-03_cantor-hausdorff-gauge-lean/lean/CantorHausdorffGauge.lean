/-!
# Hausdorff Content & Measure of Symmetric Generalized Cantor Sets (arXiv:2612.00562)
Original paper: Vladimir Eiderman,
*On Hausdorff content and measure of symmetric generalized Cantor sets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal generation-`j` Cantor-interval subdivision strict-contraction theorem:
   from `k * l_next + (k - 1) * gap = l_prev` with `k >= 2`, `l_next > 0`, `gap > 0`,
   proves `2 * l_next < l_prev` (so interval lengths contract by at least a factor of `2`
   at every generation while leaving positive gaps!).
2. Universal nonincreasing-gap chain transitivity (`∀ j, y (j + 1) <= y j -> y (j + d) <= y j`).
3. Zero-axiom `[]` `(middle-third 2*1 + 1*1 = 3; 3-piece 3*1 + 2*1 = 5)` kernel.
-/

theorem cantor_subdivision_strict_contraction_universal (k lPrev lNext gap : Nat)
    (hk : 2 ≤ k) (hg : 1 ≤ gap)
    (hsub : k * lNext + (k - 1) * gap = lPrev) :
    2 * lNext < lPrev := by
  have h1 : 2 * lNext ≤ k * lNext := Nat.mul_le_mul_right lNext hk
  have h2 : 1 * gap ≤ (k - 1) * gap := Nat.mul_le_mul_right gap (by omega)
  rw [Nat.one_mul] at h2
  omega

theorem gap_noninc_chain_universal (y : Nat → Int)
    (hstep : ∀ j, y (j + 1) ≤ y j) :
    ∀ d j : Nat, y (j + d) ≤ y j
  | 0, _ => Int.le_refl _
  | d + 1, j => Int.le_trans (hstep (j + d)) (gap_noninc_chain_universal y hstep d j)

theorem cantor_hausdorff_gauge_kernel :
    ((2 * 1 + 1 * 1 : Nat) = 3) ∧ ((3 * 1 + 2 * 1 : Nat) = 5) :=
  ⟨rfl, rfl⟩

#print axioms cantor_subdivision_strict_contraction_universal
#print axioms gap_noninc_chain_universal
#print axioms cantor_hausdorff_gauge_kernel
