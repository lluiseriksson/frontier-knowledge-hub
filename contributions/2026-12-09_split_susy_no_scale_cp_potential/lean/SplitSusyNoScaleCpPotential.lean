namespace SplitSusyNoScaleCpPotential

def normSq (xr xi : Int) : Int := xr * xr + xi * xi
def crossRe (ftR ftI cR cI fpR fpI : Int) : Int :=
  2 * ((ftR - 3 * cR) * fpR + (ftI + 3 * cI) * fpI)
def vTreeScaled (r ftR ftI cR cI fpR fpI : Int) : Int :=
  2 * r * normSq fpR fpI + crossRe ftR ftI cR cI fpR fpI
def barTheta (thQcd argDet : Int) : Int := thQcd + argDet
def gravitinoRatioNum (absC m5Cube : Int) : Int := absC * m5Cube

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
    exact hm

private theorem swap4 (a b c d : Int) : (a + b) + (c + d) = (a + c) + (b + d) := by
  rw [Int.add_assoc, ← Int.add_assoc b c d, Int.add_comm b c, Int.add_assoc c b d, ← Int.add_assoc]

theorem thm01_norm_sq_nonneg (xr xi : Int) : 0 ≤ normSq xr xi := by
  dsimp [normSq]
  exact Int.add_nonneg (sq_nonneg xr) (sq_nonneg xi)

theorem thm02_norm_sq_conj (xr xi : Int) : normSq xr (-xi) = normSq xr xi := by
  dsimp [normSq]
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem thm03_norm_sq_scale (k xr xi : Int) :
    normSq (k * xr) (k * xi) = k * k * normSq xr xi := by
  dsimp [normSq]
  have h1 : (k * xr) * (k * xr) = k * k * (xr * xr) := by
    rw [Int.mul_assoc k xr (k * xr), ← Int.mul_assoc xr k xr, Int.mul_comm xr k,
        Int.mul_assoc k xr xr, ← Int.mul_assoc k k (xr * xr)]
  have h2 : (k * xi) * (k * xi) = k * k * (xi * xi) := by
    rw [Int.mul_assoc k xi (k * xi), ← Int.mul_assoc xi k xi, Int.mul_comm xi k,
        Int.mul_assoc k xi xi, ← Int.mul_assoc k k (xi * xi)]
  rw [h1, h2, ← Int.mul_add]

theorem thm04_vacuum_flat_along_ft (r ftR ftI cR cI : Int) :
    vTreeScaled r ftR ftI cR cI 0 0 = 0 := by
  dsimp [vTreeScaled, normSq, crossRe]
  rw [Int.mul_zero, Int.mul_zero, Int.mul_zero, Int.add_zero, Int.mul_zero, Int.add_zero]

theorem thm05_cross_term_zero_at_fterm (cR cI fpR fpI : Int) :
    crossRe (3 * cR) (-(3 * cI)) cR cI fpR fpI = 0 := by
  dsimp [crossRe]
  rw [Int.sub_self, Int.add_comm (-(3 * cI)) (3 * cI), Int.add_right_neg,
      Int.zero_mul, Int.zero_mul, Int.add_zero, Int.mul_zero]

theorem thm06_vtree_at_fterm_sol (r cR cI fpR fpI : Int) :
    vTreeScaled r (3 * cR) (-(3 * cI)) cR cI fpR fpI = 2 * r * normSq fpR fpI := by
  dsimp [vTreeScaled]
  rw [thm05_cross_term_zero_at_fterm cR cI fpR fpI, Int.add_zero]

theorem thm07_vtree_nonneg_at_fterm_sol (hr : 0 ≤ r) (cR cI fpR fpI : Int) :
    0 ≤ vTreeScaled r (3 * cR) (-(3 * cI)) cR cI fpR fpI := by
  rw [thm06_vtree_at_fterm_sol r cR cI fpR fpI]
  exact Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) ≤ 2) hr) (thm01_norm_sq_nonneg fpR fpI)

theorem thm08_fterm_norm_sq_nine (cR cI : Int) :
    normSq (3 * cR) (-(3 * cI)) = 9 * normSq cR cI := by
  rw [thm02_norm_sq_conj (3 * cR) (3 * cI), thm03_norm_sq_scale 3 cR cI]
  rfl

theorem thm09_bar_theta_zero_when_cancelling (thQcd : Int) :
    barTheta thQcd (-thQcd) = 0 := by
  dsimp [barTheta]
  exact Int.add_right_neg thQcd

theorem thm10_bar_theta_cp_conserving_shift (thQcd argDet : Int) :
    barTheta (-thQcd) (-argDet) = -barTheta thQcd argDet := by
  dsimp [barTheta]
  rw [← Int.neg_add]

theorem thm11_complete_square_identity (r twoRfpR dR : Int) :
    2 * r * (twoRfpR * twoRfpR) + 2 * (2 * r) * (dR * twoRfpR) + (2 * r) * (dR * dR) =
      2 * r * ((twoRfpR + dR) * (twoRfpR + dR)) := by
  have h1 : (twoRfpR + dR) * (twoRfpR + dR) = twoRfpR * twoRfpR + 2 * (dR * twoRfpR) + dR * dR := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm twoRfpR dR]
    have h2 : dR * twoRfpR + dR * twoRfpR = 2 * (dR * twoRfpR) := by
      have ht : (2 : Int) = 1 + 1 := by decide
      rw [ht, Int.add_mul, Int.one_mul]
    rw [← Int.add_assoc (twoRfpR * twoRfpR + dR * twoRfpR) (dR * twoRfpR) (dR * dR),
        Int.add_assoc (twoRfpR * twoRfpR) (dR * twoRfpR) (dR * twoRfpR), h2]
  rw [h1, Int.mul_add (2 * r), Int.mul_add (2 * r)]
  have hc : 2 * r * (2 * (dR * twoRfpR)) = 2 * (2 * r) * (dR * twoRfpR) := by
    rw [Int.mul_comm (2 * r) (2 * (dR * twoRfpR)), Int.mul_assoc 2 (dR * twoRfpR) (2 * r),
        Int.mul_comm (dR * twoRfpR) (2 * r), ← Int.mul_assoc 2 (2 * r) (dR * twoRfpR)]
  rw [hc]

theorem thm12_two_r_v_lower_bound (hr : 0 ≤ r) (twoRfpR dR twoRfpI dI : Int) :
    0 ≤ (2 * r * (twoRfpR * twoRfpR) + 2 * (2 * r) * (dR * twoRfpR) + (2 * r) * (dR * dR)) +
        (2 * r * (twoRfpI * twoRfpI) + 2 * (2 * r) * (dI * twoRfpI) + (2 * r) * (dI * dI)) := by
  rw [thm11_complete_square_identity r twoRfpR dR, thm11_complete_square_identity r twoRfpI dI]
  have hr2 : 0 ≤ 2 * r := Int.mul_nonneg (by decide : (0 : Int) ≤ 2) hr
  exact Int.add_nonneg (Int.mul_nonneg hr2 (sq_nonneg (twoRfpR + dR)))
    (Int.mul_nonneg hr2 (sq_nonneg (twoRfpI + dI)))

theorem thm13_cross_re_neg_fp (ftR ftI cR cI fpR fpI : Int) :
    crossRe ftR ftI cR cI (-fpR) (-fpI) = -crossRe ftR ftI cR cI fpR fpI := by
  dsimp [crossRe]
  rw [Int.mul_neg, Int.mul_neg, ← Int.neg_add, Int.mul_neg]

theorem thm14_vtree_strict_pos_off_vacuum (hr : 0 < r) (cR cI fpR fpI : Int) (hfp : fpR ≠ 0) :
    0 < vTreeScaled r (3 * cR) (-(3 * cI)) cR cI fpR fpI := by
  rw [thm06_vtree_at_fterm_sol r cR cI fpR fpI]
  have hsq : 0 < fpR * fpR := by
    cases Int.lt_trichotomy fpR 0 with
    | inl hn =>
      have hp0 : 0 < -fpR := Int.neg_pos.mpr hn
      have hm := Int.mul_pos hp0 hp0
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hm
      exact hm
    | inr hrest =>
      cases hrest with
      | inl hz => exact False.elim (hfp hz)
      | inr hp0 => exact Int.mul_pos hp0 hp0
  have hnorm : 0 < normSq fpR fpI := by
    dsimp [normSq]
    have ha := Int.add_le_add_left (sq_nonneg fpI) (fpR * fpR)
    rw [Int.add_zero] at ha
    exact Int.lt_of_lt_of_le hsq ha
  exact Int.mul_pos (Int.mul_pos (by decide : (0 : Int) < 2) hr) hnorm

theorem thm15_gravitino_pos (hc : 0 < absC) (hm : 0 < m5Cube) :
    0 < gravitinoRatioNum absC m5Cube := Int.mul_pos hc hm

theorem thm16_gravitino_monotone_c (hc : c1 ≤ c2) (hm : 0 ≤ m5Cube) :
    gravitinoRatioNum c1 m5Cube ≤ gravitinoRatioNum c2 m5Cube :=
  Int.mul_le_mul_of_nonneg_right hc hm

theorem thm17_norm_sq_zero_iff_left (xi : Int) : normSq 0 xi = xi * xi := by
  dsimp [normSq]
  exact Int.zero_add (xi * xi)

theorem thm18_norm_sq_zero_iff_right (xr : Int) : normSq xr 0 = xr * xr := by
  dsimp [normSq]
  exact Int.add_zero (xr * xr)

theorem thm19_cross_re_additive (ftR ftI cR cI fpR1 fpI1 fpR2 fpI2 : Int) :
    crossRe ftR ftI cR cI (fpR1 + fpR2) (fpI1 + fpI2) =
      crossRe ftR ftI cR cI fpR1 fpI1 + crossRe ftR ftI cR cI fpR2 fpI2 := by
  dsimp [crossRe]
  rw [Int.mul_add (ftR - 3 * cR) fpR1 fpR2, Int.mul_add (ftI + 3 * cI) fpI1 fpI2,
      swap4 ((ftR - 3 * cR) * fpR1) ((ftR - 3 * cR) * fpR2)
            ((ftI + 3 * cI) * fpI1) ((ftI + 3 * cI) * fpI2),
      Int.mul_add 2]

theorem thm20_susy_shift_radius_monotone (r1 r2 : Int) (hr : r1 ≤ r2) (fpR fpI : Int) :
    2 * r1 * normSq fpR fpI ≤ 2 * r2 * normSq fpR fpI :=
  Int.mul_le_mul_of_nonneg_right
    (Int.mul_le_mul_of_nonneg_left hr (by decide : (0 : Int) ≤ 2))
    (thm01_norm_sq_nonneg fpR fpI)

end SplitSusyNoScaleCpPotential
