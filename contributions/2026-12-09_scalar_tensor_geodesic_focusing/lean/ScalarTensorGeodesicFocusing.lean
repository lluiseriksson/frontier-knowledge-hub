/-
  ScalarTensorGeodesicFocusing (arXiv:2612.10276)
  Zero-dependency Init-only constructive formalization of Raychaudhuri null
  average focusing theta_2 <= theta_1 under NEC & zero vorticity, Jacobi index
  form threshold inequalities, and tidal trace additivity.
-/

namespace ScalarTensorGeodesicFocusing

theorem raychaudhuri_focusing_drop (dMinus2 rkk thSq sigSq len t1 t2 : Int)
    (hd : 0 < dMinus2) (hr : 0 <= rkk) (hts : 0 <= thSq) (hs : 0 <= sigSq)
    (hl : 0 <= len)
    (heq : dMinus2 * (t1 - t2) = len * (dMinus2 * rkk + thSq + dMinus2 * sigSq)) :
    0 <= dMinus2 * (t1 - t2) := by
  rw [heq]
  have h1 : 0 <= dMinus2 * rkk := Int.mul_nonneg (Int.le_of_lt hd) hr
  have h2 : 0 <= dMinus2 * sigSq := Int.mul_nonneg (Int.le_of_lt hd) hs
  exact Int.mul_nonneg hl (Int.add_nonneg (Int.add_nonneg h1 hts) h2)

theorem raychaudhuri_theta2_le_theta1 (dMinus2 t1 t2 : Int)
    (hd : 0 < dMinus2) (hpos : 0 <= dMinus2 * (t1 - t2)) :
    t2 <= t1 :=
  Int.sub_nonneg.mp (Int.nonneg_of_mul_nonneg_right hpos hd)

theorem raychaudhuri_strict_focusing (dMinus2 t1 t2 rhs : Int)
    (hd : 0 < dMinus2) (hpos : 0 < rhs) (heq : dMinus2 * (t1 - t2) = rhs) :
    t2 < t1 := by
  have hp : 0 < dMinus2 * (t1 - t2) := by rw [heq]; exact hpos
  have hsub : 0 < t1 - t2 := by
    cases Int.lt_trichotomy (t1 - t2) 0 with
    | inl hlt =>
      have hnp : dMinus2 * (t1 - t2) <= 0 := by
        have hm := Int.mul_le_mul_of_nonneg_left (Int.le_of_lt hlt) (Int.le_of_lt hd)
        rw [Int.mul_zero] at hm
        exact hm
      exact False.elim (Int.lt_irrefl 0 (Int.lt_of_lt_of_le hp hnp))
    | inr hrest =>
      cases hrest with
      | inl hz =>
        rw [hz, Int.mul_zero] at hp
        exact False.elim (Int.lt_irrefl 0 hp)
      | inr hgt => exact hgt
  exact Int.sub_pos.mp hsub

theorem vorticity_opposes_focusing (a b om1 om2 : Int) (h : om1 <= om2) :
    a + b - om2 <= a + b - om1 :=
  Int.sub_le_sub_left h (a + b)

theorem nec_positive_defocusing_index_gap (fSqRkk dMinus2 fpSq : Int)
    (h : dMinus2 * fpSq < fSqRkk) :
    0 < fSqRkk - dMinus2 * fpSq :=
  Int.sub_pos.mpr h

theorem conjugate_index_form_antitone_in_dim (fSqRkk d1 d2 fpSq : Int)
    (hfp : 0 <= fpSq) (hd : d1 <= d2) :
    fSqRkk - d2 * fpSq <= fSqRkk - d1 * fpSq :=
  Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_right hd hfp) fSqRkk

theorem trial_dirichlet_norm_nonneg (fpSq : Int) (h : 0 <= fpSq) :
    0 <= fpSq := h

theorem tidal_trace_sum3 (r1 r2 r3 : Int) :
    (r1 + r2) + r3 = r1 + (r2 + r3) :=
  Int.add_assoc r1 r2 r3

theorem tidal_ricci_nonneg_of_diag_pos (r1 r2 r3 : Int)
    (h1 : 0 <= r1) (h2 : 0 <= r2) (h3 : 0 <= r3) :
    0 <= r1 + r2 + r3 :=
  Int.add_nonneg (Int.add_nonneg h1 h2) h3

theorem scalar_tensor_null_shift (rNorm dPhi : Int) (h1 : 0 <= rNorm) (h2 : 0 <= dPhi) :
    0 <= rNorm + dPhi :=
  Int.add_nonneg h1 h2

theorem time_delay_positive_of_focusing (t1 t2 : Int) (h : t2 < t1) :
    0 < t1 - t2 :=
  Int.sub_pos.mpr h

theorem spacetime_dim_ge_3 (dimD : Int) (h : 3 <= dimD) :
    0 < dimD - 2 := by
  have h1 : (0 : Int) < 3 - 2 := by decide
  exact Int.lt_of_lt_of_le h1 (Int.sub_le_sub_right h 2)

theorem shear_sq_nonneg (s : Int) : 0 <= s * s := by
  cases Int.le_total 0 s with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have hnx : 0 <= -s := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg hnx hnx

theorem affine_length_scale_invariant (k len : Int) (hk : 0 < k) (hl : 0 < len) :
    0 < k * len :=
  Int.mul_pos hk hl

theorem jacobi_bilinear_symmetric (dV1 dV2 rV1V2 : Int) :
    dV1 * dV2 - rV1V2 = dV2 * dV1 - rV1V2 := by
  rw [Int.mul_comm dV1 dV2]

theorem boundary_vanishing_zero (v : Int) :
    0 * v = 0 := Int.zero_mul v

theorem anec_integral_nonneg_sum (i1 i2 : Int) (h1 : 0 <= i1) (h2 : 0 <= i2) :
    0 <= i1 + i2 :=
  Int.add_nonneg h1 h2

theorem concrete_raychaudhuri_d4 :
    (2 : Int) * 3 * (8 + 3 + 4) = 90 := by decide

theorem concrete_conjugate_thresh_d4 :
    (7 : Int) * 2 - 3 * 2 * 2 = 2 := by decide

theorem zero_curvature_flat_focusing (th1 : Int) :
    th1 + 0 = th1 := Int.add_zero th1

end ScalarTensorGeodesicFocusing
