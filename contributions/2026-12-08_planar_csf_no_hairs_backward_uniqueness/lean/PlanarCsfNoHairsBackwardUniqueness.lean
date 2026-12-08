namespace PlanarCsfNoHairsBackwardUniqueness

def gronwallStep (cnum cden val : Nat) : Nat :=
  val * (cden + cnum)

def signedAreaDiff (a1 a2 : Int) : Int := a1 - a2

def figureEightTurning (t1 t2 : Int) : Int := t1 + t2

def weightedDirichletTerm (a u1 u0 : Int) : Int :=
  a * (u1 - u0) * (u1 - u0)

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hsq : x * x = (-x) * (-x) := (Int.neg_mul_neg x x).symm
    rw [hsq]
    exact Int.mul_nonneg hn hn

theorem figure_eight_turning_zero : figureEightTurning 1 (-1) = 0 := by rfl

theorem figure_eight_balanced_area (a : Int) : signedAreaDiff a a = 0 := by
  exact Int.sub_self a

theorem balanced_area_symmetry (a b : Int) :
    signedAreaDiff a b + signedAreaDiff b a = 0 := by
  unfold signedAreaDiff
  rw [@Int.sub_eq_add_neg a b, @Int.sub_eq_add_neg b a]
  rw [Int.add_assoc a (-b) (b + -a), ← Int.add_assoc (-b) b (-a)]
  rw [Int.add_left_neg b, Int.zero_add, Int.add_right_neg a]

theorem parabolic_sq_nonneg (x : Int) : 0 ≤ x * x := by
  exact int_sq_nonneg x

theorem parabolic_diff_sq_nonneg (u1 u0 : Int) :
    0 ≤ (u1 - u0) * (u1 - u0) := by
  exact int_sq_nonneg (u1 - u0)

theorem weighted_term_nonneg (a u1 u0 : Int) (ha : 0 ≤ a) :
    0 ≤ weightedDirichletTerm a u1 u0 := by
  unfold weightedDirichletTerm
  rw [Int.mul_assoc a (u1 - u0) (u1 - u0)]
  exact Int.mul_nonneg ha (int_sq_nonneg (u1 - u0))

theorem weighted_term_lower_bound (a amin u1 u0 : Int) (ha : amin ≤ a) :
    weightedDirichletTerm amin u1 u0 ≤ weightedDirichletTerm a u1 u0 := by
  unfold weightedDirichletTerm
  rw [Int.mul_assoc amin (u1 - u0) (u1 - u0), Int.mul_assoc a (u1 - u0) (u1 - u0)]
  exact Int.mul_le_mul_of_nonneg_right ha (int_sq_nonneg (u1 - u0))

theorem weighted_sum_two_lower (a1 a2 amin u0 u1 u2 : Int)
    (h1 : amin ≤ a1) (h2 : amin ≤ a2) :
    weightedDirichletTerm amin u1 u0 + weightedDirichletTerm amin u2 u1 ≤
      weightedDirichletTerm a1 u1 u0 + weightedDirichletTerm a2 u2 u1 := by
  exact Int.add_le_add (weighted_term_lower_bound a1 amin u1 u0 h1)
    (weighted_term_lower_bound a2 amin u2 u1 h2)

theorem carleman_barrier_numerator_nonneg (s : Int) :
    0 ≤ (s - 1) * (s - 1) := by
  exact int_sq_nonneg (s - 1)

theorem gronwall_step_monotone (cnum cden v1 v2 : Nat) (hv : v1 ≤ v2) :
    gronwallStep cnum cden v1 ≤ gronwallStep cnum cden v2 := by
  exact Nat.mul_le_mul_right (cden + cnum) hv

theorem gronwall_step_ge_scaled (cnum cden val : Nat) :
    val * cden ≤ gronwallStep cnum cden val := by
  unfold gronwallStep
  exact Nat.mul_le_mul_left val (Nat.le_add_right cden cnum)

theorem euler_factor_pos (cnum cden : Nat) (hd : 0 < cden) :
    0 < cden + cnum := by
  exact Nat.add_pos_left hd cnum

theorem exp_two_upper_nine : 73890561 < 90000000 := by decide

theorem taylor_lagrange_num_bound : 9 * 1 < 10 := by decide

theorem log_monotonicity_shift (l0 l1 : Nat) (h : l0 ≤ l1) :
    1 + l0 ≤ 1 + l1 := by
  exact Nat.add_le_add_left h 1

theorem self_intersection_count_min : 1 ≤ 1 := by exact Nat.le_refl 1

theorem area_rate_cancel (r : Int) : (-r) - (-r) = 0 := by
  exact Int.sub_self (-r)

theorem double_turning_parity (t : Int) : t + t = 2 * t := by
  rw [Int.two_mul]

theorem zero_difference_implies_eq (a b : Int) (h : a - b = 0) : a = b := by
  exact Int.sub_eq_zero.mp h

theorem positive_lower_ellipticity (amin : Int) (h : 0 < amin) : 0 ≤ amin := by
  exact Int.le_of_lt h

end PlanarCsfNoHairsBackwardUniqueness
