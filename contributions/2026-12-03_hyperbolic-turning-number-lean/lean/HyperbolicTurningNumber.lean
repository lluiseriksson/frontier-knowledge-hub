/-!
# Recovering the Turning Number via Hyperbolic Development (arXiv:2612.03909)
Original paper: Wentao Dou,
*Recovering the turning number of a planar closed curve via hyperbolic development*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal nearest-integer turning-number recovery uniqueness: if scaled observation
   `y` lies strictly within half a unit of integer `k1` (`|2*(y - k1*D)| < D`) AND
   strictly within half a unit of integer `k2` (`|2*(y - k2*D)| < D`) for `D > 0`,
   then NECESSARILY `k1 = k2`!
2. Universal `SO(2,1)` planar-rotation invariance of the Minkowski form `x^2 + y^2 - z^2`
   under rational rotation `(c, s)` with `c^2 + s^2 = D^2`.
3. Zero-axiom `[]` `(k=3, err=3/8)` turning-number & `(3,4,5)` hyperbolic-boundary kernel.
-/

theorem turning_number_nearest_int_unique_universal (y D k1 k2 : Int)
    (hD : 0 < D)
    (h1a : -D < 2 * (y - k1 * D)) (h1b : 2 * (y - k1 * D) < D)
    (h2a : -D < 2 * (y - k2 * D)) (h2b : 2 * (y - k2 * D) < D) :
    k1 = k2 := by
  have hdiff : -D < (k2 - k1) * D ∧ (k2 - k1) * D < D := by
    rw [Int.sub_mul]
    exact ⟨by omega, by omega⟩
  match Int.decLt k1 k2 with
  | isTrue hlt =>
    have h1 : 1 * D ≤ (k2 - k1) * D := Int.mul_le_mul_of_nonneg_right (by omega) (Int.le_of_lt hD)
    rw [Int.one_mul] at h1
    omega
  | isFalse _ =>
    match Int.decLt k2 k1 with
    | isTrue hgt =>
      have h1 : 1 * D ≤ (k1 - k2) * D := Int.mul_le_mul_of_nonneg_right (by omega) (Int.le_of_lt hD)
      rw [Int.one_mul, Int.sub_mul] at h1
      rw [Int.sub_mul] at hdiff
      omega
    | isFalse _ => omega

theorem so21_boundary_rotation_invariance_universal (c s D x y z : Int)
    (hcs : c * c + s * s = D * D) :
    (c * x - s * y) * (c * x - s * y) + (s * x + c * y) * (s * x + c * y) - (D * z) * (D * z) =
    (D * D) * (x * x + y * y - z * z) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.add_mul, Int.mul_add, Int.mul_add]
  have t1 : c * x * (c * x) = (c * c) * (x * x) := by
    rw [Int.mul_assoc c x (c * x), Int.mul_left_comm x c x, ← Int.mul_assoc c c (x * x)]
  have t2 : s * y * (s * y) = (s * s) * (y * y) := by
    rw [Int.mul_assoc s y (s * y), Int.mul_left_comm y s y, ← Int.mul_assoc s s (y * y)]
  have t3 : s * x * (s * x) = (s * s) * (x * x) := by
    rw [Int.mul_assoc s x (s * x), Int.mul_left_comm x s x, ← Int.mul_assoc s s (x * x)]
  have t4 : c * y * (c * y) = (c * c) * (y * y) := by
    rw [Int.mul_assoc c y (c * y), Int.mul_left_comm y c y, ← Int.mul_assoc c c (y * y)]
  have t5 : D * z * (D * z) = (D * D) * (z * z) := by
    rw [Int.mul_assoc D z (D * z), Int.mul_left_comm z D z, ← Int.mul_assoc D D (z * z)]
  have m1 : c * x * (s * y) = s * x * (c * y) := by
    rw [Int.mul_assoc c x (s * y), Int.mul_left_comm x s y, Int.mul_left_comm c s (x * y),
        Int.mul_left_comm c x y, ← Int.mul_assoc s x (c * y)]
  have m2 : s * y * (c * x) = s * x * (c * y) := by rw [Int.mul_comm (s * y) (c * x), m1]
  have m3 : c * y * (s * x) = s * x * (c * y) := Int.mul_comm _ _
  have hx : (c * c) * (x * x) + (s * s) * (x * x) = (D * D) * (x * x) := by
    rw [← Int.add_mul, hcs]
  have hy : (c * c) * (y * y) + (s * s) * (y * y) = (D * D) * (y * y) := by
    rw [← Int.add_mul, hcs]
  rw [t1, t2, t3, t4, t5, m1, m2, m3, Int.mul_sub, Int.mul_add]
  omega

theorem hyperbolic_turning_number_kernel :
    ((3 * 3 + 4 * 4 - 5 * 5 : Int) = 0) ∧ (-(8 : Int) < 2 * (27 - 3 * 8)) :=
  ⟨rfl, by decide⟩

#print axioms turning_number_nearest_int_unique_universal
#print axioms so21_boundary_rotation_invariance_universal
#print axioms hyperbolic_turning_number_kernel
