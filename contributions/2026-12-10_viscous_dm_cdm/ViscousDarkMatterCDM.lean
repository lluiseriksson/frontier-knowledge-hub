namespace ViscousDarkMatterCDM

theorem interaction_term_cancels_in_total_dark (drDm drDe visQ Q dragDm dragDe : Int)
    (h1 : drDm = visQ + Q - dragDm) (h2 : drDe = -Q - dragDe) :
    drDm + drDe = visQ - (dragDm + dragDe) := by
  rw [h1, h2]
  have hL : (visQ + Q - dragDm) + (-Q - dragDe) =
      (visQ + -(dragDm + dragDe)) + (Q + -Q) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add]
    ac_rfl
  have hR : visQ - (dragDm + dragDe) = visQ + -(dragDm + dragDe) := by
    simp only [Int.sub_eq_add_neg]
  rw [hL, hR, Int.add_right_neg, Int.add_zero]

theorem cpl_at_present_epoch (w0 wa : Int) :
    w0 + wa * (1 - 1) = w0 := by
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem cpl_slope_difference (w0 wa a1 a2 : Int) :
    (w0 + wa * (1 - a2)) - (w0 + wa * (1 - a1)) = wa * (a1 - a2) := by
  have hL : (w0 + wa * (1 - a2)) - (w0 + wa * (1 - a1)) =
      (wa * a1 + -(wa * a2)) + ((w0 + -w0) + (wa + -wa)) := by
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.mul_one]
    simp only [Int.neg_add, Int.neg_neg]
    ac_rfl
  have hR : wa * (a1 - a2) = wa * a1 + -(wa * a2) := by
    simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
  rw [hL, hR]
  simp only [Int.add_right_neg, Int.add_zero]

theorem cpl_monotone_for_neg_wa (wa a1 a2 : Int)
    (hwa : wa <= 0) (ha : a1 <= a2) :
    wa * (1 - a1) <= wa * (1 - a2) := by
  apply Int.le_of_sub_nonneg
  have hd : wa * (1 - a2) - wa * (1 - a1) = (-wa) * (a2 - a1) := by
    have hL : wa * (1 - a2) - wa * (1 - a1) =
        (wa * a1 + -(wa * a2)) + (wa + -wa) := by
      simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg, Int.mul_one]
      simp only [Int.neg_add, Int.neg_neg]
      ac_rfl
    have hR : (-wa) * (a2 - a1) = wa * a1 + -(wa * a2) := by
      simp only [Int.sub_eq_add_neg, Int.mul_add, Int.mul_neg]
      simp only [Int.neg_mul, Int.neg_neg]
      ac_rfl
    rw [hL, hR, Int.add_right_neg, Int.add_zero]
  rw [hd]
  have hneg : 0 <= -wa := by
    have ht := Int.add_le_add_right hwa (-wa)
    rw [Int.zero_add, Int.add_right_neg] at ht
    exact ht
  exact Int.mul_nonneg hneg (Int.sub_nonneg_of_le ha)

theorem viscosity_source_nonneg (H zeta : Int) (hz : 0 <= zeta) :
    0 <= 9 * (H * H) * zeta := by
  have hh : 0 <= H * H := by
    match Int.le_total 0 H with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn : 0 <= -H := by
        have ht := Int.add_le_add_right h (-H)
        rw [Int.zero_add, Int.add_right_neg] at ht
        exact ht
      have hs : (-H) * (-H) = H * H := by rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]
      rw [← hs]
      exact Int.mul_nonneg hn hn
  exact Int.mul_nonneg (Int.mul_nonneg (Int.natCast_nonneg 9) hh) hz

theorem friedmann_component_sum_nonneg (r rB rDm rDe : Int)
    (hr : 0 <= r) (hb : 0 <= rB) (hdm : 0 <= rDm) (hde : 0 <= rDe) :
    0 <= r + rB + rDm + rDe :=
  Int.add_nonneg (Int.add_nonneg (Int.add_nonneg hr hb) hdm) hde

theorem gamma_de_phantom_gap (w : Int) (hw : -1 <= w) :
    0 <= 1 + w := by
  have ht := Int.add_le_add_left hw 1
  rw [Int.add_right_neg] at ht
  exact ht

theorem radiation_matter_equality_identity (omr omm zeq : Int)
    (h : omr * (1 + zeq) = omm) :
    omr + omr * zeq = omm := by
  rw [← h, Int.mul_add, Int.mul_one]

theorem baryon_conservation_step (rho1 rho2 scale3 : Int)
    (h : rho1 * scale3 = rho2) :
    rho1 * scale3 - rho2 = 0 := by
  rw [h, Int.sub_self]

theorem radiation_dominates_early_ratio (rhoR rhoB invA : Int)
    (hpos : 0 <= rhoR) (hb : 0 <= rhoB) (ha : 1 <= invA) :
    rhoR * rhoB <= rhoR * rhoB * invA := by
  have hprod : 0 <= rhoR * rhoB := Int.mul_nonneg hpos hb
  have h1 := Int.mul_le_mul_of_nonneg_left ha hprod
  simpa only [Int.mul_one] using h1

theorem flat_flrw_lapse_sign : (-1 : Int) * 1 * 1 = -1 := rfl

theorem stress_energy_trace_pressure (rhoDM pEff : Int) :
    rhoDM - 3 * pEff + 3 * pEff = rhoDM := by
  simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem deceleration_param_identity (qNum h2 : Int) :
    (h2 - qNum) + qNum = h2 := by
  simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]

theorem viscous_pressure_shift_le (p0 bulk : Int) (hb : 0 <= bulk) :
    p0 - bulk <= p0 := by
  apply Int.le_of_sub_nonneg
  have h1 : p0 - (p0 - bulk) = bulk + (p0 + -p0) := by
    simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    ac_rfl
  rw [h1, Int.add_right_neg, Int.add_zero]
  exact hb

theorem chi_squared_total_sum (c1 c2 c3 c4 : Int)
    (h1 : 0 <= c1) (h2 : 0 <= c2) (h3 : 0 <= c3) (h4 : 0 <= c4) :
    0 <= c1 + c2 + c3 + c4 :=
  Int.add_nonneg (Int.add_nonneg (Int.add_nonneg h1 h2) h3) h4

theorem coupling_positive_feeds_dm (Q drag : Int) (hQ : 0 <= Q) (_hd : 0 <= drag) :
    -drag <= Q - drag := by
  have h1 := Int.add_le_add_right hQ (-drag)
  rw [Int.zero_add] at h1
  simpa only [Int.sub_eq_add_neg] using h1

theorem effective_eos_sum_weights (w0 wa : Int) :
    (w0 + wa) - wa = w0 := by
  simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem hubble_squared_monotone (c r1 r2 : Int) (hc : 0 <= c) (hr : r1 <= r2) :
    c * r1 <= c * r2 :=
  Int.mul_le_mul_of_nonneg_left hr hc

theorem scale_factor_positive_pow (a : Nat) (ha : 1 <= a) :
    1 <= a * a * a :=
  Nat.mul_le_mul (Nat.mul_le_mul ha ha) ha

theorem radiation_exponent_four_gt_three : (3 : Nat) < 4 :=
  Nat.lt_succ_self 3

end ViscousDarkMatterCDM
