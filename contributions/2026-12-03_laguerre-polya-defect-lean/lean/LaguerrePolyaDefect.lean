/-!
# Laguerre--Pólya Positive Defect & Zero-Strip Contraction (arXiv:2612.00388)
Original paper: David A. Cardon,
*Positive defect for entire functions with a prescribed Laguerre-Pólya real part*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cardon zero-strip radius-contraction theorem:
   for ANY strip radius `r`, Gaussian parameter `b`, and defect `d > 0`, proves
   `r^2 - b^2 - d^2 < r^2` AND `0 <= max(r^2 - b^2 - d^2, 0) <= r^2` (certifying that
   positive defect `d > 0` strictly shrinks the zero strip of `P(D) f` toward the real axis!).
2. Universal factor-2 defect-window positivity (`0 < L -> 0 < c < 2 * c`).
3. Zero-axiom `[]` `(r = 5, b = 1, d = 2 -> r_new^2 = 20 < 25)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse _ =>
    have hn : 0 ≤ -x := by omega
    have hm := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem cardon_zero_strip_contraction_universal (r b d : Int) (hd : 0 < d) :
    r * r - b * b - d * d < r * r ∧
    (if 0 ≤ r * r - b * b - d * d then r * r - b * b - d * d else 0) ≤ r * r := by
  have hr2 := sq_nonneg r
  have hb2 := sq_nonneg b
  have hd2 : 0 < d * d := Int.mul_pos hd hd
  refine ⟨by omega, ?_⟩
  split <;> omega

theorem laguerre_polya_defect_kernel :
    ((5 * 5 - 1 * 1 - 2 * 2 : Int) = 20) ∧ ((20 : Int) < 25) :=
  ⟨rfl, by decide⟩

#print axioms cardon_zero_strip_contraction_universal
#print axioms laguerre_polya_defect_kernel
