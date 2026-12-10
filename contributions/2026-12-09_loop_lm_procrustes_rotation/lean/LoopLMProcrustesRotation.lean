-- LoopLMProcrustesRotation.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09976

namespace LoopLMProcrustesRotation

def rot2X (c s x y : Int) : Int := c * x - s * y

def rot2Y (c s x y : Int) : Int := s * x + c * y

def normSq2 (x y : Int) : Int := x * x + y * y

def didSum (a1 a2 b1 b2 : Int) : Int := (b1 - a1) + (b2 - a2)

def householderReflectNum (u1 u2 d x y : Int) : Int := d * x - 2 * u1 * (u1 * x + u2 * y)

theorem rot2_norm_preserves (c s x y : Int) (hcs : c * c + s * s = 1) :
    normSq2 (rot2X c s x y) (rot2Y c s x y) = normSq2 x y := by
  dsimp [normSq2, rot2X, rot2Y]
  have hx : (c * x - s * y) * (c * x - s * y) =
      c * c * (x * x) + s * s * (y * y) + -(2 * c * s * x * y) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    have h2 : 2 * c * s * x * y = c * x * (s * y) + s * y * (c * x) := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.add_mul, Int.add_mul]
      ac_rfl
    rw [h2, Int.neg_add]
    ac_rfl
  have hy : (s * x + c * y) * (s * x + c * y) =
      s * s * (x * x) + c * c * (y * y) + 2 * c * s * x * y := by
    simp only [Int.add_mul, Int.mul_add]
    have h2 : 2 * c * s * x * y = s * x * (c * y) + c * y * (s * x) := by
      have c2 : (2 : Int) = 1 + 1 := rfl
      rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.add_mul, Int.add_mul]
      ac_rfl
    rw [h2]
    ac_rfl
  rw [hx, hy]
  have ha : c * c * (x * x) + s * s * (y * y) + -(2 * c * s * x * y) +
      (s * s * (x * x) + c * c * (y * y) + 2 * c * s * x * y) =
      (c * c + s * s) * (x * x) + (c * c + s * s) * (y * y) +
      (-(2 * c * s * x * y) + 2 * c * s * x * y) := by
    rw [Int.add_mul, Int.add_mul]
    ac_rfl
  rw [ha, hcs, Int.one_mul, Int.one_mul, Int.add_left_neg, Int.add_zero]

theorem rot2_identity (x y : Int) :
    rot2X 1 0 x y = x ∧ rot2Y 1 0 x y = y := by
  dsimp [rot2X, rot2Y]
  exact ⟨by rw [Int.one_mul, Int.zero_mul, Int.sub_zero], by rw [Int.zero_mul, Int.one_mul, Int.zero_add]⟩

theorem rot2_quarter_turn (x y : Int) :
    rot2X 0 1 x y = -y ∧ rot2Y 0 1 x y = x := by
  dsimp [rot2X, rot2Y]
  exact ⟨by rw [Int.zero_mul, Int.one_mul, Int.zero_sub], by rw [Int.one_mul, Int.zero_mul, Int.add_zero]⟩

theorem rot2_dot_preserves (c s x1 y1 x2 y2 : Int) (hcs : c * c + s * s = 1) :
    rot2X c s x1 y1 * rot2X c s x2 y2 + rot2Y c s x1 y1 * rot2Y c s x2 y2 = x1 * x2 + y1 * y2 := by
  dsimp [rot2X, rot2Y]
  have c1 : -(s * y1 * (c * x2)) + c * y1 * (s * x2) = 0 := by
    have heq : c * y1 * (s * x2) = s * y1 * (c * x2) := by ac_rfl
    rw [heq, Int.add_left_neg]
  have c2 : -(c * x1 * (s * y2)) + s * x1 * (c * y2) = 0 := by
    have heq : s * x1 * (c * y2) = c * x1 * (s * y2) := by ac_rfl
    rw [heq, Int.add_left_neg]
  have ha : (c * x1 + -(s * y1)) * (c * x2 + -(s * y2)) + (s * x1 + c * y1) * (s * x2 + c * y2) =
      (c * c + s * s) * (x1 * x2) + (c * c + s * s) * (y1 * y2) +
      ((-(s * y1 * (c * x2)) + c * y1 * (s * x2)) + (-(c * x1 * (s * y2)) + s * x1 * (c * y2))) := by
    simp only [Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, ha, c1, c2, Int.add_zero, Int.add_zero, hcs, Int.one_mul, Int.one_mul]

theorem normSq2_nonneg (x y : Int) : 0 <= normSq2 x y := by
  dsimp [normSq2]
  have hsq : ∀ t : Int, 0 <= t * t := fun t => by
    if ht : 0 <= t then exact Int.mul_nonneg ht ht else
      have hp : 0 < 0 - t := Int.sub_pos.mpr (Int.lt_of_not_ge ht)
      rw [Int.zero_sub] at hp
      rw [← Int.neg_mul_neg t t]
      exact Int.mul_nonneg (Int.le_of_lt hp) (Int.le_of_lt hp)
  exact Int.add_nonneg (hsq x) (hsq y)

theorem normSq2_even (x y : Int) : normSq2 (-x) (-y) = normSq2 x y := by
  dsimp [normSq2]
  rw [Int.neg_mul_neg, Int.neg_mul_neg]

theorem didSum_eq_sum_diff (a1 a2 b1 b2 : Int) :
    didSum a1 a2 b1 b2 = (b1 + b2) - (a1 + a2) := by
  dsimp [didSum]
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  ac_rfl

theorem didSum_monotone_b (a1 a2 b1 b2 c1 c2 : Int) (h1 : b1 <= c1) (h2 : b2 <= c2) :
    didSum a1 a2 b1 b2 <= didSum a1 a2 c1 c2 := by
  dsimp [didSum]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  exact Int.add_le_add (Int.add_le_add_right h1 (-a1)) (Int.add_le_add_right h2 (-a2))

theorem didSum_zero_shift (a1 a2 : Int) : didSum a1 a2 a1 a2 = 0 := by
  dsimp [didSum]
  rw [Int.sub_self, Int.sub_self, Int.add_zero]

theorem didSum_upper_bound_ind (a1 a2 b1 b2 : Int)
    (ha1 : 0 <= a1) (ha2 : 0 <= a2) (hb1 : b1 <= 1) (hb2 : b2 <= 1) :
    didSum a1 a2 b1 b2 <= 2 := by
  dsimp [didSum]
  have d1 : b1 - a1 <= 1 := by
    rw [Int.sub_eq_add_neg]
    have hna := Int.neg_nonpos_of_nonneg ha1
    simpa [Int.add_zero] using Int.add_le_add hb1 hna
  have d2 : b2 - a2 <= 1 := by
    rw [Int.sub_eq_add_neg]
    have hna := Int.neg_nonpos_of_nonneg ha2
    simpa [Int.add_zero] using Int.add_le_add hb2 hna
  exact Int.add_le_add d1 d2

theorem shift_depth_telescope3 (p0 p1 p2 p3 : Int) :
    (p1 - p0) + (p2 - p1) + (p3 - p2) = p3 - p0 := by
  simp only [Int.sub_eq_add_neg]
  have ha : p1 + -p0 + (p2 + -p1) + (p3 + -p2) = (p1 + -p1) + (p2 + -p2) + (p3 + -p0) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_right_neg, Int.zero_add, Int.zero_add]

theorem householder_perp_invariant (u1 u2 d x y : Int) (hperp : u1 * x + u2 * y = 0) :
    householderReflectNum u1 u2 d x y = d * x := by
  dsimp [householderReflectNum]
  rw [hperp, Int.mul_zero, Int.sub_zero]

theorem householder_parallel_neg (u1 u2 : Int) :
    householderReflectNum u1 u2 (u1 * u1 + u2 * u2) u1 u2 = -(u1 * u1 + u2 * u2) * u1 := by
  dsimp [householderReflectNum]
  have h2 : 2 * u1 * (u1 * u1 + u2 * u2) = (u1 * u1 + u2 * u2) * u1 + (u1 * u1 + u2 * u2) * u1 := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul, Int.add_mul]
    ac_rfl
  rw [h2, Int.sub_eq_add_neg, Int.neg_add]
  have ha : (u1 * u1 + u2 * u2) * u1 + (-((u1 * u1 + u2 * u2) * u1) + -((u1 * u1 + u2 * u2) * u1)) =
      ((u1 * u1 + u2 * u2) * u1 + -((u1 * u1 + u2 * u2) * u1)) + -((u1 * u1 + u2 * u2) * u1) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add, Int.neg_mul]

theorem harm_dir_antipode_neg (u s : Int) :
    s - u = -(u - s) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]

theorem procrustes_frobenius_expand (a b : Int) :
    (a - b) * (a - b) = a * a + b * b - 2 * a * b := by
  rw [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.mul_add, Int.neg_mul, Int.mul_neg, Int.neg_mul_neg]
  have h2 : 2 * a * b = a * b + b * a := by
    have c2 : (2 : Int) = 1 + 1 := rfl
    rw [c2, Int.add_mul, Int.one_mul, Int.add_mul, Int.mul_comm b a]
  rw [Int.sub_eq_add_neg, h2, Int.neg_add]
  ac_rfl

theorem argmax_margin_shift_invariant (a b c : Int) :
    (a + c) - (b + c) = a - b := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add]
  have ha : a + c + (-b + -c) = (a + -b) + (c + -c) := by ac_rfl
  rw [ha, Int.add_right_neg, Int.add_zero]

theorem loop_layer_count_zero_gap (l : Int) : l - l = 0 := Int.sub_self l

theorem householder_sq_norm_3_check : (1 : Int) * 1 + 2 * 2 + 2 * 2 = 9 := rfl

theorem procrustes_zero_rot_err : normSq2 (3 - 3) (4 - 4) = 0 := rfl

theorem rot2_neg_quarter_turn (x y : Int) :
    rot2X 0 (-1) x y = y ∧ rot2Y 0 (-1) x y = -x := by
  dsimp [rot2X, rot2Y]
  exact ⟨by rw [Int.zero_mul, Int.neg_mul, Int.one_mul, Int.zero_sub, Int.neg_neg], by rw [Int.neg_mul, Int.one_mul, Int.zero_mul, Int.add_zero]⟩

end LoopLMProcrustesRotation
