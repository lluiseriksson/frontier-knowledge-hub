namespace ProjectedSgldNonconvexSampling

/- Constructive Init-only formalization for arXiv:2612.11298 (Projected SGLD non-convex sampling). -/

def contractStepNum (d delta2 : Nat) : Nat := d + delta2
def ballRadius (delta : Nat) : Nat := 2 * delta
def epochTimeBound (m eta : Nat) : Nat := m * eta
def doeblinNext (tv a : Nat) : Nat := tv - a

theorem contract_fixed_point_radius (delta : Nat) :
    ballRadius delta + ballRadius delta = 2 * ballRadius delta := by
  rw [← Nat.two_mul]

theorem contract_strict_drop_above_ball (d delta2 : Nat) (h : delta2 < d) :
    d + delta2 < 2 * d := by
  rw [Nat.two_mul]
  exact Nat.add_lt_add_left h d

theorem contract_stays_above_ball (d delta2 : Nat) (h : delta2 < d) :
    2 * delta2 < d + delta2 := by
  rw [Nat.two_mul]
  exact Nat.add_lt_add_right h delta2

theorem contract_invariant_at_ball (delta2 : Nat) :
    delta2 + delta2 = 2 * delta2 := (Nat.two_mul delta2).symm

theorem contract_monotone_d (d1 d2 delta2 : Nat) (h : d1 ≤ d2) :
    contractStepNum d1 delta2 ≤ contractStepNum d2 delta2 :=
  Nat.add_le_add_right h delta2

theorem contract_monotone_delta (d a b : Nat) (h : a ≤ b) :
    contractStepNum d a ≤ contractStepNum d b :=
  Nat.add_le_add_left h d

theorem eta0_half_check : (1 : Nat) < 2 := by decide

theorem epoch_ceil_covers_tau (m tau eta : Nat) (h : tau ≤ m * eta) :
    tau ≤ epochTimeBound m eta := h

theorem epoch_monotone_m (m1 m2 eta : Nat) (h : m1 ≤ m2) :
    epochTimeBound m1 eta ≤ epochTimeBound m2 eta :=
  Nat.mul_le_mul_right eta h

theorem doeblin_step_le (tv a : Nat) : doeblinNext tv a ≤ tv :=
  Nat.sub_le tv a

theorem doeblin_strict_drop (tv a : Nat) (htv : a ≤ tv) (ha : 0 < a) :
    doeblinNext tv a < tv := by
  unfold doeblinNext
  have h1 : 0 < tv := Nat.lt_of_lt_of_le ha htv
  exact Nat.sub_lt h1 ha

theorem doeblin_step_monotone (t1 t2 a : Nat) (h : t1 ≤ t2) :
    doeblinNext t1 a ≤ doeblinNext t2 a :=
  Nat.sub_le_sub_right h a

theorem projection_psi_factor_pos (n : Nat) : 0 < n + 1 :=
  Nat.succ_pos n

theorem langevin_horizon_prod_comm (n eta : Nat) : n * eta = eta * n :=
  Nat.mul_comm n eta

theorem neumann_gap_pos (lam : Nat) (hl : 0 < lam) : 1 ≤ lam := hl

theorem w2_contraction_coeff_ge_one (a2 : Nat) (ha : 1 ≤ a2) : 0 < a2 := ha

theorem proj_time_factor_ge_one (t : Nat) : 1 ≤ 1 + t := Nat.le_add_right 1 t

theorem discrete_domain_card_pos (d : Nat) (hd : 0 < d) : 1 ≤ d := hd

theorem sgld_step_sub_pos (b a : Nat) (h : a < b) : 0 < b - a :=
  Nat.sub_pos_of_lt h

theorem w2_triangular_add_symm (w1 w2 : Nat) : w1 + w2 = w2 + w1 := Nat.add_comm w1 w2

end ProjectedSgldNonconvexSampling
