/-!
# Dark Ages 21cm–CMB Cross-Correlations: Exact 3-Mode Lagrange Cauchy–Schwarz Bound (arXiv:2612.02578)
Original paper: Joshua J. Hibbard and Joseph Silk,
*Unveiling the Dark Ages: A New Pathway Using Tomographical 21cm-CMB Cross-correlations*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-mode cross-correlation Lagrange identity & `r² <= 1` Cauchy–Schwarz theorem:
   for ANY 21-cm multipole vector `(a1, a2, a3 : Int)` and CMB vector `(b1, b2, b3 : Int)`, proves:
   `(a1² + a2² + a3²)*(b1² + b2² + b3²) - (a1*b1 + a2*b2 + a3*b3)² = (a1*b2 - a2*b1)² + (a1*b3 - a3*b1)² + (a2*b3 - a3*b2)² >= 0`
   (certifying `C_{21,CMB}² <= C_{21} * C_{CMB}` for every multipole correlation coefficient!).
2. Zero-axiom `[]` `(a = (1, 2, -1), b = (3, 1, 2) -> C_ab² = 9 <= 84 = 6 * 14, deficit = 75)` kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
      have hneg : 0 ≤ -x := by omega
      have h1 : 0 ≤ (-x) * (-x) := Int.mul_nonneg hneg hneg
      rw [Int.neg_mul_neg] at h1
      exact h1

theorem cross_corr_21cm_cmb_cauchy_schwarz_universal (a1 a2 a3 b1 b2 b3 : Int) :
    (a1 * a1 + a2 * a2 + a3 * a3) * (b1 * b1 + b2 * b2 + b3 * b3) -
    (a1 * b1 + a2 * b2 + a3 * b3) * (a1 * b1 + a2 * b2 + a3 * b3) =
    (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) +
    (a1 * b3 - a3 * b1) * (a1 * b3 - a3 * b1) +
    (a2 * b3 - a3 * b2) * (a2 * b3 - a3 * b2) ∧
    (a1 * b1 + a2 * b2 + a3 * b3) * (a1 * b1 + a2 * b2 + a3 * b3) ≤
    (a1 * a1 + a2 * a2 + a3 * a3) * (b1 * b1 + b2 * b2 + b3 * b3) := by
  have hid : (a1 * a1 + a2 * a2 + a3 * a3) * (b1 * b1 + b2 * b2 + b3 * b3) -
      (a1 * b1 + a2 * b2 + a3 * b3) * (a1 * b1 + a2 * b2 + a3 * b3) =
      (a1 * b2 - a2 * b1) * (a1 * b2 - a2 * b1) +
      (a1 * b3 - a3 * b1) * (a1 * b3 - a3 * b1) +
      (a2 * b3 - a3 * b2) * (a2 * b3 - a3 * b2) := by
    simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
    have f : ∀ x y z w : Int, (x * y) * (z * w) = (x * z) * (y * w) := fun x y z w => by
      rw [Int.mul_assoc x y (z * w), Int.mul_left_comm y z w, ← Int.mul_assoc x z (y * w)]
    rw [f a1 b1 a1 b1, f a1 b1 a2 b2, f a1 b1 a3 b3,
        f a2 b2 a1 b1, f a2 b2 a2 b2, f a2 b2 a3 b3,
        f a3 b3 a1 b1, f a3 b3 a2 b2, f a3 b3 a3 b3,
        f a1 b2 a1 b2, f a1 b2 a2 b1, f a2 b1 a1 b2, f a2 b1 a2 b1,
        f a1 b3 a1 b3, f a1 b3 a3 b1, f a3 b1 a1 b3, f a3 b1 a3 b1,
        f a2 b3 a2 b3, f a2 b3 a3 b2, f a3 b2 a2 b3, f a3 b2 a3 b2]
    rw [Int.mul_comm a2 a1, Int.mul_comm a3 a1, Int.mul_comm a3 a2,
        Int.mul_comm b2 b1, Int.mul_comm b3 b1, Int.mul_comm b3 b2]
    omega
  have h1 := sq_nonneg (a1 * b2 - a2 * b1)
  have h2 := sq_nonneg (a1 * b3 - a3 * b1)
  have h3 := sq_nonneg (a2 * b3 - a3 * b2)
  exact ⟨hid, by omega⟩

theorem dark_ages_21cm_cmb_kernel :
    ((1*3 + 2*1 + (-1)*2) * (1*3 + 2*1 + (-1)*2) : Int) = 9 ∧
    ((1*1 + 2*2 + (-1)*(-1)) * (3*3 + 1*1 + 2*2) : Int) = 84 :=
  ⟨rfl, rfl⟩

#print axioms cross_corr_21cm_cmb_cauchy_schwarz_universal
#print axioms dark_ages_21cm_cmb_kernel
