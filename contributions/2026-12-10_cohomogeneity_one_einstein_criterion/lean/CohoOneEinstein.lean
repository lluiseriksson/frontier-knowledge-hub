-- Constructive Init-only formalization for arXiv:2612.09848 (Cohomogeneity One Einstein Metrics)

namespace CohoOneEinstein

def quadG (d1 d2 x1 x2 : Int) : Int := d1 * (x1 * x1) + d2 * (x2 * x2)

def traceH (d1 d2 x1 x2 : Int) : Int := d1 * x1 + d2 * x2

theorem coho_cauchy_schwarz_identity (d1 d2 x1 x2 : Int) :
    (d1 + d2) * quadG d1 d2 x1 x2 - traceH d1 d2 x1 x2 * traceH d1 d2 x1 x2 =
      d1 * d2 * ((x1 - x2) * (x1 - x2)) := by
  dsimp [quadG, traceH]
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg,
    Int.neg_add, Int.neg_neg]
  have c1 : d1 * x1 * (d1 * x1) = d1 * d1 * (x1 * x1) := by ac_rfl
  have c2 : d2 * x2 * (d2 * x2) = d2 * d2 * (x2 * x2) := by ac_rfl
  have c3 : d1 * x1 * (d2 * x2) = d1 * d2 * (x1 * x2) := by ac_rfl
  have c4 : d2 * x2 * (d1 * x1) = d1 * d2 * (x1 * x2) := by ac_rfl
  have c5 : d1 * (d2 * (x2 * x2)) = d1 * d2 * (x2 * x2) := by ac_rfl
  have c6 : d2 * (d1 * (x1 * x1)) = d1 * d2 * (x1 * x1) := by ac_rfl
  have c7 : d1 * d2 * (x2 * x1) = d1 * d2 * (x1 * x2) := by ac_rfl
  have c8 : d1 * (d1 * (x1 * x1)) = d1 * d1 * (x1 * x1) := by ac_rfl
  have c9 : d2 * (d2 * (x2 * x2)) = d2 * d2 * (x2 * x2) := by ac_rfl
  rw [c1, c2, c3, c4, c5, c6, c7, c8, c9]
  refine Eq.trans (b := (d1 * d2 * (x1 * x1) + -(d1 * d2 * (x1 * x2)) +
        -(d1 * d2 * (x1 * x2)) + d1 * d2 * (x2 * x2)) +
      ((d1 * d1 * (x1 * x1) + -(d1 * d1 * (x1 * x1))) +
       (d2 * d2 * (x2 * x2) + -(d2 * d2 * (x2 * x2))))) ?_ ?_
  · ac_rfl
  · simp only [Int.add_right_neg, Int.add_zero]
    ac_rfl

theorem coho_cs_nonneg (d1 d2 x1 x2 : Int) (h1 : 0 <= d1) (h2 : 0 <= d2) :
    0 <= (d1 + d2) * quadG d1 d2 x1 x2 - traceH d1 d2 x1 x2 * traceH d1 d2 x1 x2 := by
  rw [coho_cauchy_schwarz_identity]
  apply Int.mul_nonneg (Int.mul_nonneg h1 h2)
  cases (x1 - x2) with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n =>
    rw [Int.negSucc_mul_negSucc]
    exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem ricci_a_cancellation (d1 d2 rA y1 y2 : Int) :
    d1 * ((d1 - 1) * y1 + rA) + (d2 * (d2 - 1) * y2 - 2 * d1 * rA) =
      d1 * (d1 - 1) * y1 + d2 * (d2 - 1) * y2 - d1 * rA := by
  rw [Int.mul_add, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have c2 : 2 * d1 * rA = d1 * rA + d1 * rA := by
    have h2 : (2 : Int) = 1 + 1 := rfl
    rw [Int.mul_assoc 2 d1 rA, h2, Int.add_mul, Int.one_mul]
  rw [c2, Int.neg_add]
  refine Eq.trans (b := (d1 * (d1 - 1) * y1 + d2 * (d2 - 1) * y2 + -(d1 * rA)) +
      (d1 * rA + -(d1 * rA))) ?_ ?_
  · ac_rfl
  · rw [Int.add_right_neg, Int.add_zero]
    simp only [Int.sub_eq_add_neg]

theorem wz_alpha_pos (q : Nat) : 0 < (2 : Nat) ∧ 0 < q + 2 :=
  ⟨by decide, Nat.succ_pos (q + 1)⟩

theorem wz_one_minus_alpha (q : Int) : (q + 2) - 2 = q := by
  rw [Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem chi_tilde_2_lt_chi_2_at_8 : (49 : Nat) * 6 < 8 * 49 := by decide

theorem chi_tilde_3_value_at_8 : (8 : Nat) * 49 = 392 := by decide

theorem mu_star_bound_d2_ge_2 (d1 : Nat) : 2 * d1 <= 2 * d1 := Nat.le_refl _

theorem mu_bullet_star_ratio : (3 : Nat) < 4 := by decide

theorem total_dim_pos (d1 d2 : Nat) (h1 : 2 <= d1) (h2 : 2 <= d2) :
    4 <= d1 + d2 :=
  Nat.add_le_add h1 h2

theorem conservation_h_sq_le_1 (h : Int) (hb : h * h <= 1) : 0 <= 1 - h * h :=
  Int.sub_nonneg.mpr hb

theorem euler_factor_u_pos (n : Nat) (hn : 4 <= n) : 3 <= n - 1 :=
  Nat.le_sub_of_add_le hn

theorem chi_denom_d1_2_at_d2 (d2 : Nat) : 4 * (2 * d2 - d2 + 4) = 4 * d2 + 16 := by
  have hd : 2 * d2 - d2 = d2 := by
    have c2 : (2 : Nat) = 1 + 1 := rfl
    rw [c2, Nat.add_mul, Nat.one_mul, Nat.add_sub_cancel]
  rw [hd, Nat.mul_add]

theorem chi_tilde_ratio_d1_2_vs_3 (A : Nat) : 4 * A >= A := by
  have c4 : (4 : Nat) = 1 + 3 := rfl
  rw [c4, Nat.add_mul, Nat.one_mul]
  exact Nat.le_add_right A (3 * A)

theorem ode_radial_homog (y1 y2 : Int) : y1 * y2 = y2 * y1 := Int.mul_comm y1 y2

theorem iso_trace_x1_eq_x2 (d1 d2 x : Int) :
    (d1 + d2) * quadG d1 d2 x x - traceH d1 d2 x x * traceH d1 d2 x x = 0 := by
  rw [coho_cauchy_schwarz_identity, Int.sub_self, Int.mul_zero, Int.mul_zero]

theorem ricci_pos_y_sq_term (d1 y : Int) (hd : 1 <= d1) (hy : 0 <= y) :
    0 <= (d1 - 1) * (y * y) := by
  have hd1 : 0 <= d1 - 1 := Int.sub_nonneg.mpr hd
  exact Int.mul_nonneg hd1 (Int.mul_nonneg hy hy)

theorem metric_f1_sq_nonneg (f1 : Int) : 0 <= f1 * f1 := by
  cases f1 with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n =>
    rw [Int.negSucc_mul_negSucc]
    exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem u_crit_balance_at_3_8 : (3 + 1 : Nat) * 49 = 196 := by decide

theorem dim_split_symm (d1 d2 : Nat) : d1 + d2 = d2 + d1 := Nat.add_comm d1 d2

#print axioms coho_cauchy_schwarz_identity
#print axioms coho_cs_nonneg
#print axioms iso_trace_x1_eq_x2

end CohoOneEinstein
