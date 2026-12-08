namespace MinkowskiNonlinearTails

/-- Centrifugal Regge-Wheeler difference `ell * (ell + 1) - k * (k + 1)`. -/
def multipoleDiff (ell k : Int) : Int := ell * (ell + 1) - k * (k + 1)

/-- Null-cone radial separation `v - u`. -/
def nullSep (v u : Int) : Int := v - u

/-- Minkowski invariant interval `t * t - r * r`. -/
def minkInterval (t r : Int) : Int := t * t - r * r

theorem multipoleDiff_diag_zero (ell : Int) : multipoleDiff ell ell = 0 :=
  Int.sub_self (ell * (ell + 1))

theorem multipoleDiff_antisymm (ell k : Int) :
    multipoleDiff k ell = -(multipoleDiff ell k) := by
  dsimp [multipoleDiff]
  rw [Int.sub_eq_add_neg (a := ell * (ell + 1)) (b := k * (k + 1))]
  rw [Int.neg_add, Int.neg_neg, Int.add_comm (-(ell * (ell + 1))) (k * (k + 1))]
  rw [← Int.sub_eq_add_neg]

theorem multipoleDiff_factor (ell k : Int) :
    multipoleDiff ell k = (ell - k) * (ell + k + 1) := by
  dsimp [multipoleDiff]
  rw [Int.sub_mul, Int.mul_add (ell) (ell + k) 1, Int.mul_add k (ell + k) 1]
  rw [Int.mul_add ell ell k, Int.mul_add k ell k, Int.mul_one, Int.mul_one]
  rw [Int.mul_comm k ell]
  rw [Int.mul_add ell ell 1, Int.mul_add k k 1, Int.mul_one, Int.mul_one]
  rw [Int.sub_eq_add_neg (a := ell * ell + ell * k + ell) (b := ell * k + k * k + k)]
  rw [Int.neg_add (a := ell * k + k * k) (b := k)]
  rw [Int.neg_add (a := ell * k) (b := k * k)]
  rw [Int.add_assoc (ell * ell) (ell * k) ell]
  rw [Int.add_comm (ell * k) ell, ← Int.add_assoc (ell * ell) ell (ell * k)]
  rw [Int.add_assoc (ell * ell + ell) (ell * k) (-(ell * k) + -(k * k) + -k)]
  rw [Int.add_assoc (-(ell * k)) (-(k * k)) (-k)]
  rw [← Int.add_assoc (ell * k) (-(ell * k)) (-(k * k) + -k)]
  rw [Int.add_right_neg, Int.zero_add]
  rw [← Int.add_assoc (ell * ell + ell) (-(k * k)) (-k), Int.sub_eq_add_neg (a := ell * ell + ell) (b := k * k + k), Int.neg_add (a := k * k) (b := k), ← Int.add_assoc (ell * ell + ell) (-(k * k)) (-k)]

theorem multipoleDiff_quadrupole_eq : multipoleDiff 2 2 = 0 := rfl

theorem multipoleDiff_dipole_quad : multipoleDiff 2 1 = 4 := by decide

theorem multipoleDiff_nonneg {ell k : Int} (h1 : k <= ell) (h2 : 0 <= ell + k + 1) :
    0 <= multipoleDiff ell k := by
  rw [multipoleDiff_factor]
  exact Int.mul_nonneg (Int.sub_nonneg.mpr h1) h2

theorem nullSep_retarded_advanced (t r : Int) :
    nullSep (t + r) (t - r) = 2 * r := by
  dsimp [nullSep]
  rw [Int.sub_eq_add_neg (a := t + r) (b := t - r)]
  rw [Int.sub_eq_add_neg (a := t) (b := r), Int.neg_add (a := t) (b := -r), Int.neg_neg]
  rw [Int.add_assoc t r (-t + r), Int.add_comm r (-t + r)]
  rw [Int.add_assoc (-t) r r, ← Int.two_mul r]
  rw [← Int.add_assoc t (-t) (2 * r), Int.add_right_neg, Int.zero_add]

theorem nullSum_retarded_advanced (t r : Int) :
    (t + r) + (t - r) = 2 * t := by
  rw [Int.sub_eq_add_neg, Int.add_assoc t r (t + -r), Int.add_comm r (t + -r)]
  rw [Int.add_assoc t (-r) r, Int.add_left_neg, Int.add_zero]
  exact (Int.two_mul t).symm

theorem minkInterval_factored (t r : Int) :
    minkInterval t r = (t + r) * (t - r) := by
  dsimp [minkInterval]
  rw [Int.mul_sub, Int.add_mul, Int.add_mul, Int.mul_comm r t]
  rw [Int.sub_eq_add_neg (a := t * t + t * r) (b := t * r + r * r)]
  rw [Int.neg_add, Int.add_assoc (t * t) (t * r) (-(t * r) + -(r * r))]
  rw [← Int.add_assoc (t * r) (-(t * r)) (-(r * r)), Int.add_right_neg, Int.zero_add]
  rw [← Int.sub_eq_add_neg]

theorem minkInterval_pos_timelike {t r : Int} (h1 : r < t) (h2 : -t < r) :
    0 < minkInterval t r := by
  rw [minkInterval_factored]
  have hp : 0 < t + r := by
    have ha := Int.add_lt_add_left h2 t
    rw [Int.add_right_neg] at ha
    exact ha
  exact Int.mul_pos hp (Int.sub_pos.mpr h1)

theorem nullSep_origin_zero (t : Int) : nullSep t t = 0 := Int.sub_self t

theorem tail_mimicker_quadratic_ratio : (16 : Int) = 2 * 8 := rfl

theorem harmonic_mode_ell_pos (ell : Nat) (hl : 1 <= ell) : 0 < ell := hl

theorem radiation_order_cube_nonneg {r : Int} (hr : 0 <= r) :
    0 <= r * (r * r) := Int.mul_nonneg hr (Int.mul_nonneg hr hr)

theorem scri_null_cone_comm (u v : Int) : u + v = v + u := Int.add_comm u v

theorem second_order_source_nonneg (aSq : Int) :
    0 <= aSq * aSq := by
  by_cases ha : 0 <= aSq
  · exact Int.mul_nonneg ha ha
  · have hn : 0 <= -aSq := by
      have t := Int.neg_le_neg (Int.le_of_lt (Int.not_le.mp ha))
      rw [Int.neg_zero] at t
      exact t
    have hh := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hh
    exact hh

theorem bh_tail_power_decay {k : Nat} (hk : 2 <= k) : 1 <= k :=
  Nat.le_trans (by decide : 1 <= 2) hk

theorem flat_minkowski_metric_diag : (1 : Int) + (-1) = 0 := Int.add_right_neg 1

theorem double_null_radius_pos {r : Int} (hr : 0 < r) : 0 < 2 * r :=
  Int.mul_pos (by decide : (0 : Int) < 2) hr

theorem master_equation_radial_step_pos (n : Nat) : 0 < n + 1 := Nat.succ_pos n

end MinkowskiNonlinearTails
