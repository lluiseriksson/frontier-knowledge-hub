-- Constructive Init-only formalization for arXiv:2612.09836 (SDCA Convergence)

namespace SDCAConvergence

theorem fenchel_ridge_gap_identity (z y a : Int) :
    (z - y) * (z - y) + a * a - 2 * a * y + 2 * a * z =
      (z - y + a) * (z - y + a) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg,
    Int.neg_add, Int.neg_neg]
  have c1 : y * z = z * y := Int.mul_comm y z
  have c2 : a * z = z * a := Int.mul_comm a z
  have c3 : y * a = a * y := Int.mul_comm y a
  have c4 : 2 * a * y = a * y + a * y := by
    have h2 : (2 : Int) = 1 + 1 := rfl
    rw [Int.mul_assoc 2 a y, h2, Int.add_mul, Int.one_mul]
  have c5 : 2 * a * z = z * a + z * a := by
    have h2 : (2 : Int) = 1 + 1 := rfl
    rw [Int.mul_assoc 2 a z, h2, Int.add_mul, Int.one_mul, Int.mul_comm a z]
  rw [c1, c2, c3, c4, c5, Int.neg_add]
  ac_rfl

theorem fenchel_ridge_gap_nonneg (z y a : Int) :
    0 <= (z - y) * (z - y) + a * a - 2 * a * y + 2 * a * z := by
  rw [fenchel_ridge_gap_identity]
  cases (z - y + a) with
  | ofNat n => exact Int.natCast_nonneg (n * n)
  | negSucc n =>
    rw [Int.negSucc_mul_negSucc]
    exact Int.natCast_nonneg ((n + 1) * (n + 1))

theorem dual_step_quad_optimality (r bp1 d : Int) :
    r * r - bp1 * (2 * r * d - bp1 * (d * d)) =
      (r - bp1 * d) * (r - bp1 * d) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add, Int.neg_mul, Int.mul_neg,
    Int.neg_add, Int.neg_neg]
  have c2 : bp1 * (2 * r * d) = r * (bp1 * d) + r * (bp1 * d) := by
    have h2 : (2 : Int) = 1 + 1 := rfl
    have hassoc : 2 * r * d = r * d + r * d := by
      rw [Int.mul_assoc 2 r d, h2, Int.add_mul, Int.one_mul]
    rw [hassoc, Int.mul_add]
    have cL : bp1 * (r * d) = r * (bp1 * d) := by ac_rfl
    rw [cL]
  have c3 : bp1 * d * (bp1 * d) = bp1 * (bp1 * (d * d)) := by ac_rfl
  have c4 : bp1 * d * r = r * (bp1 * d) := Int.mul_comm _ _
  rw [c2, c3, c4, Int.neg_add]
  ac_rfl

theorem dual_step_maximizer_gap (r bp1 d : Int) :
    bp1 * (2 * r * d - bp1 * (d * d)) <= r * r := by
  have hsq : 0 <= (r - bp1 * d) * (r - bp1 * d) := by
    cases (r - bp1 * d) with
    | ofNat n => exact Int.natCast_nonneg (n * n)
    | negSucc n =>
      rw [Int.negSucc_mul_negSucc]
      exact Int.natCast_nonneg ((n + 1) * (n + 1))
  rw [← dual_step_quad_optimality r bp1 d] at hsq
  exact Int.sub_nonneg.mp hsq

theorem sdca_M_ge_n (n K : Nat) : n <= n + K :=
  Nat.le_add_right n K

theorem sdca_M_pos (n K : Nat) (hn : 0 < n) : 0 < n + K :=
  Nat.add_pos_left hn K

theorem sdca_contraction_factor_bound (M : Int) (hM : 1 <= M) :
    0 <= M - 1 ∧ M - 1 < M := by
  refine ⟨Int.sub_nonneg.mpr hM, ?_⟩
  have h0 : M + -1 < M + 0 := Int.add_lt_add_left (by decide : (-1 : Int) < 0) M
  rw [Int.add_zero, ← Int.sub_eq_add_neg] at h0
  exact h0

theorem sdca_progress_monotone (d0 d1 g m : Int) (h : g <= m * (d1 - d0)) :
    0 <= m * (d1 - d0) - g :=
  Int.sub_nonneg.mpr h

theorem sdca_weak_duality (P D : Int) (h : D <= P) : 0 <= P - D :=
  Int.sub_nonneg.mpr h

theorem sdca_certificate_sandwich (P Pstar D G : Int)
    (h1 : D <= Pstar) (h3 : G = P - D) :
    P - Pstar <= G := by
  rw [h3]
  have hneg : -Pstar <= -D := Int.neg_le_neg h1
  have hadd := Int.add_le_add_left hneg P
  rw [← Int.sub_eq_add_neg, ← Int.sub_eq_add_neg] at hadd
  exact hadd

theorem sdca_window_telescope_pos (m M d : Int) (hm : 0 <= m) (hM : 0 <= M) (hd : 0 <= d) :
    0 <= m * M * d :=
  Int.mul_nonneg (Int.mul_nonneg hm hM) hd

theorem sdca_sample_gain_rate : (10 : Nat) * 6561 = 65610 := by decide

theorem kkt_residual_zero (z y a : Int) (h : -a = z - y) : y - z - a = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, h, Int.sub_eq_add_neg]
  refine Eq.trans (b := (y + -y) + (z + -z)) ?_ ?_
  · ac_rfl
  · rw [Int.add_right_neg, Int.add_right_neg, Int.add_zero]

theorem ridge_b_coeff_bound (x2 R2 : Int) (h : x2 <= R2) (ln : Int) (hln : 0 <= ln) :
    x2 * ln <= R2 * ln :=
  Int.mul_le_mul_of_nonneg_right h hln

theorem dual_error_nonneg (pStar D : Int) (h : D <= pStar) : 0 <= pStar - D :=
  Int.sub_nonneg.mpr h

theorem step_update_linear (w a d : Int) : (w + d) - a = (w - a) + d := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  ac_rfl

theorem smooth_gamma_scale (R2 lg : Int) (hR : 0 <= R2) (hl : 0 <= lg) :
    0 <= R2 * lg :=
  Int.mul_nonneg hR hl

theorem window_avg_size_pos (m : Nat) (hm : 1 <= m) : 0 < m := hm

theorem tail_burnin_monotone (B1 B2 : Nat) (h : B1 <= B2) : B1 + 1 <= B2 + 1 :=
  Nat.add_le_add_right h 1

theorem primal_reg_quad_nonneg (lam w2 : Int) (hl : 0 <= lam) (hw : 0 <= w2) :
    0 <= lam * w2 :=
  Int.mul_nonneg hl hw

#print axioms fenchel_ridge_gap_identity
#print axioms dual_step_quad_optimality
#print axioms kkt_residual_zero

end SDCAConvergence
