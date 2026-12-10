namespace TwoTerminalLowDist

theorem inner_outer_sandwich (rBT rTrue rWA : Int)
    (h1 : rWA <= rTrue) (h2 : rTrue <= rBT) :
    rWA <= rBT :=
  Int.le_trans h1 h2

theorem low_distortion_coincidence (rBT rTrue rWA : Int)
    (h1 : rWA <= rTrue) (h2 : rTrue <= rBT) (hEq : rBT <= rWA) :
    rTrue = rBT :=
  Int.le_antisymm h2 (Int.le_trans hEq h1)

theorem bt_polymatroid_sum_from_marginals (r1 r2 ix iy : Int)
    (h1 : ix <= r1) (h2 : iy <= r2) :
    ix + iy <= r1 + r2 :=
  Int.add_le_add h1 h2

theorem nonincreasing_first_coord (f1 f2 : Int) (h : f2 <= f1) :
    0 <= f1 - f2 :=
  Int.sub_nonneg_of_le h

theorem nonincreasing_two_step (f0 f1 f2 : Int)
    (h1 : f1 <= f0) (h2 : f2 <= f1) :
    f2 <= f0 :=
  Int.le_trans h2 h1

theorem midpoint_convex_cleared (f1 f2 fMid : Int)
    (h : 2 * fMid <= f1 + f2) :
    fMid + fMid <= f1 + f2 := by
  rw [← Int.two_mul]
  exact h

theorem diagonal_distortion_zero_refl (x : Int) :
    x - x = 0 :=
  Int.sub_self x

theorem nonzero_distortion_positive (d : Int) (h : 0 < d) :
    0 <= d :=
  Int.le_of_lt h

theorem distortion_budget_slack (dTarget dActual : Int)
    (h : dActual <= dTarget) :
    0 <= dTarget - dActual :=
  Int.sub_nonneg_of_le h

theorem distortion_threshold_strict (d d0 : Int)
    (h0 : 0 <= d) (hlt : d < d0) :
    0 < d0 :=
  Int.lt_of_le_of_lt h0 hlt

theorem conditional_mutual_info_nonneg (i1 i2 : Int)
    (h1 : 0 <= i1) (h2 : 0 <= i2) :
    0 <= i1 + i2 :=
  Int.add_nonneg h1 h2

theorem joint_mi_bounds_conditional (iJoint iCond : Int)
    (h : iCond <= iJoint) :
    0 <= iJoint - iCond :=
  Int.sub_nonneg_of_le h

theorem time_sharing_weight_complement (lam : Int) :
    lam + (1 - lam) = 1 := by
  rw [Int.sub_eq_add_neg, ← Int.add_assoc, Int.add_comm lam 1, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem convex_combination_bounds (lam a b : Int)
    (hl0 : 0 <= lam) (hl1 : lam <= 1) (hab : a <= b) :
    a <= lam * b + (1 - lam) * a := by
  have hba : 0 <= b - a := Int.sub_nonneg_of_le hab
  have hp : 0 <= lam * (b - a) := Int.mul_nonneg hl0 hba
  have hid : lam * b + (1 - lam) * a = a + lam * (b - a) := by
    simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.one_mul]
    simp only [Int.neg_mul, Int.mul_neg]
    have e1 : lam * b + (a + -(lam * a)) = a + (lam * b + -(lam * a)) := by ac_rfl
    exact e1
  have hl_guard := hl1
  rw [hid]
  have hs := Int.add_le_add_left hp a
  rw [Int.add_zero] at hs
  exact hs

theorem achievable_rate_nonneg (r : Int) (h : 0 <= r) :
    0 <= r + 0 := by
  rw [Int.add_zero]
  exact h

theorem sum_rate_exceeds_joint_mi (r1 r2 iJoint : Int)
    (h : iJoint <= r1 + r2) :
    0 <= (r1 + r2) - iJoint :=
  Int.sub_nonneg_of_le h

theorem wyner_ziv_rate_above_lossy (rWZ rLossy : Int)
    (h : rLossy <= rWZ) :
    0 <= rWZ - rLossy :=
  Int.sub_nonneg_of_le h

theorem slope_weighted_fbt (r : Int)
    (h : 0 <= r) (hr : r <= 1) :
    0 <= r * 1 + (1 - r) * 1 := by
  have h1 : r * 1 + (1 - r) * 1 = 1 := by
    rw [Int.mul_one, Int.mul_one, Int.sub_eq_add_neg, ← Int.add_assoc, Int.add_comm r 1, Int.add_assoc, Int.add_right_neg, Int.add_zero]
  have _guard1 := h
  have _guard2 := hr
  rw [h1]
  exact Int.le.intro 1 rfl

theorem corner_point_exchange_sym (r1 r2 : Int) :
    r1 + r2 = r2 + r1 :=
  Int.add_comm r1 r2

theorem zero_distortion_entropy_match (hXY hX hY : Int)
    (heq : hXY = hX + hY) :
    hXY - hX = hY := by
  rw [heq, Int.add_comm, Int.add_sub_cancel]

end TwoTerminalLowDist
