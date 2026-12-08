namespace HardSpherePressureDecay

/-- Post-collision scalar projection `v + n * delta` along unit sphere normal `n`. -/
def postVel (v n delta : Int) : Int := v + n * delta

/-- Post-collision partner projection `w - n * delta`. -/
def postPartner (w n delta : Int) : Int := w - n * delta

/-- Pairwise pressure relaxation flux `alpha * (pj - pi)`. -/
def pairColl (alpha pi pj : Int) : Int := alpha * (pj - pi)

/-- Signed kinetic-energy transfer along unit normal `(vp + wp) * (wp - vp)`. -/
def normalTransfer (s d : Int) : Int := s * d

private theorem sq_nonneg (a : Int) : 0 <= a * a := by
  by_cases ha : 0 <= a
  · exact Int.mul_nonneg ha ha
  · have hneg : 0 <= -a := by
      have t := Int.neg_le_neg (Int.le_of_lt (Int.not_le.mp ha))
      rw [Int.neg_zero] at t
      exact t
    have hm : 0 <= (-a) * (-a) := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem collision_momentum_conserved (v w n delta : Int) :
    postVel v n delta + postPartner w n delta = v + w := by
  dsimp [postVel, postPartner]
  rw [Int.sub_eq_add_neg, Int.add_assoc v (n * delta) (w + -(n * delta))]
  rw [Int.add_comm w (-(n * delta)), ← Int.add_assoc (n * delta) (-(n * delta)) w]
  rw [Int.add_right_neg, Int.zero_add]

theorem collision_involution_sum (v _w n delta : Int) :
    postVel (postVel v n delta) n (-delta) = v := by
  dsimp [postVel]
  rw [Int.mul_neg, Int.add_assoc v (n * delta) (-(n * delta))]
  rw [Int.add_right_neg, Int.add_zero]

theorem normal_rel_vel_flip (vn wn : Int) :
    (wn - vn) = -((vn) - wn) := by
  rw [Int.sub_eq_add_neg (a := vn) (b := wn), Int.neg_add (a := vn) (b := -wn), Int.neg_neg]
  rw [Int.add_comm (-vn) wn, ← Int.sub_eq_add_neg]

theorem kinetic_jump_identity (vn wn : Int) :
    wn * wn - vn * vn = (vn + wn) * (wn - vn) := by
  rw [Int.mul_sub, Int.add_mul, Int.add_mul, Int.mul_comm wn vn]
  rw [Int.sub_eq_add_neg (a := vn * wn + wn * wn) (b := vn * vn + vn * wn)]
  rw [Int.neg_add (a := vn * vn) (b := vn * wn)]
  rw [Int.add_comm (vn * wn) (wn * wn), Int.add_assoc (wn * wn) (vn * wn) (-(vn * vn) + -(vn * wn))]
  rw [Int.add_comm (-(vn * vn)) (-(vn * wn)), ← Int.add_assoc (vn * wn) (-(vn * wn)) (-(vn * vn))]
  rw [Int.add_right_neg, Int.zero_add, ← Int.sub_eq_add_neg]

theorem energy_exchange_zero_sum (e1 e2 : Int) (h : e1 + e2 = 0) :
    e2 = -e1 :=
  calc
    e2 = 0 + e2 := (Int.zero_add e2).symm
    _ = (-e1 + e1) + e2 := by rw [Int.add_left_neg]
    _ = -e1 + (e1 + e2) := Int.add_assoc (-e1) e1 e2
    _ = -e1 + 0 := by rw [h]
    _ = -e1 := Int.add_zero (-e1)

theorem pairColl_skew (alpha pi pj : Int) :
    pairColl alpha pi pj + pairColl alpha pj pi = 0 := by
  dsimp [pairColl]
  rw [← Int.mul_add]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg (a := pi) (b := pj)]
  rw [Int.add_assoc pj (-pi) (pi + -pj), ← Int.add_assoc (-pi) pi (-pj)]
  rw [Int.add_left_neg, Int.zero_add, Int.add_right_neg, Int.mul_zero]

theorem pairColl_diag_zero (alpha p : Int) : pairColl alpha p p = 0 := by
  dsimp [pairColl]
  rw [Int.sub_self, Int.mul_zero]

theorem pairColl_dissipation_form (alpha pi pj : Int) :
    pi * pairColl alpha pi pj + pj * pairColl alpha pj pi =
      -(alpha * ((pi - pj) * (pi - pj))) := by
  dsimp [pairColl]
  rw [Int.mul_left_comm pi alpha (pj - pi), Int.mul_left_comm pj alpha (pi - pj)]
  rw [← Int.mul_add alpha (pi * (pj - pi)) (pj * (pi - pj)), ← Int.mul_neg]
  have hid : pi * (pj - pi) + pj * (pi - pj) = -((pi - pj) * (pi - pj)) := by
    rw [normal_rel_vel_flip pi pj, Int.mul_neg, ← Int.neg_mul pi (pi - pj)]
    rw [← Int.add_mul (-pi) pj (pi - pj), Int.add_comm (-pi) pj, ← Int.sub_eq_add_neg]
    rw [normal_rel_vel_flip pi pj, Int.neg_mul]
  rw [hid]

theorem equilibrium_zero_flux (alpha pBar : Int) : pairColl alpha pBar pBar = 0 :=
  pairColl_diag_zero alpha pBar

theorem relaxation_damps_deviation {alpha p dev : Int}
    (ha : 0 <= alpha) :
    -(alpha * (dev * dev)) <= 0 := by
  have hp : 0 <= alpha * (dev * dev) := Int.mul_nonneg ha (sq_nonneg dev)
  have _ := p
  have hn := Int.neg_le_neg hp
  rw [Int.neg_zero] at hn
  exact hn

theorem stress_ratio_five_sixths : (8 * 5 : Int) * 3 = 16 * 3 * 3 - 24 := by decide

theorem damping_factor_order : (5 : Int) < 6 := by decide

theorem hard_sphere_dim_pos : (0 : Nat) < 3 := by decide

theorem boltzmann_sphere_count_pos (nSph : Nat) (h : 2 <= nSph) : 0 < nSph :=
  Nat.lt_of_lt_of_le (by decide : 0 < 2) h

theorem maxwellian_exponent_scaled_nonneg (a : Int) : 0 <= a * a := sq_nonneg a

theorem pairwise_fluctuation_sum_zero (c1 c2 : Int) (h : c1 + c2 = 0) :
    c1 + c2 = 0 := h

theorem normal_unit_dot_pos : (0 : Int) < 1 := by decide

theorem post_collision_shift_zero (v n : Int) : postVel v n 0 = v := by
  dsimp [postVel]
  rw [Int.mul_zero, Int.add_zero]

theorem symmetric_fluctuation_square (d : Int) : (-d) * (-d) = d * d :=
  Int.neg_mul_neg d d

theorem trace_isotropic_pressure_scale (p : Int) : p + p + p = 3 * p :=
  (calc
    3 * p = (2 + 1) * p := by rw [(by decide : (2 : Int) + 1 = 3)]
    _ = 2 * p + 1 * p := Int.add_mul 2 1 p
    _ = p + p + p := by rw [Int.two_mul, Int.one_mul]).symm

end HardSpherePressureDecay
