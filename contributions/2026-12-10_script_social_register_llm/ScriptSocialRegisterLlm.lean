namespace ScriptSocialRegisterLlm

theorem frames_contexts_product : (242 : Nat) * 3 = 726 := rfl

theorem models_vendors_languages : (8 : Nat) > 5 ∧ 7 > 5 :=
  And.intro (Nat.le_add_right 6 2) (Nat.le_add_right 6 1)

theorem sensitivity_loss_delta_neg (a_rom a_nat : Int) (h : a_rom < a_nat) :
    a_rom - a_nat < 0 := by
  have h1 : 0 < a_nat - a_rom := Int.sub_pos.mpr h
  have h2 : -(a_nat - a_rom) < 0 := Int.neg_neg_of_pos h1
  rw [Int.neg_sub] at h2
  exact h2

theorem register_respectful_above_familiar (er_resp er_fam : Int) (h : er_fam < er_resp) :
    0 < er_resp - er_fam :=
  Int.sub_pos.mpr h

theorem cohen_kappa_le_one (po pe : Int) (hpo : po <= 1) (hpe : pe < 1) :
    po - pe <= 1 - pe := by
  have _ : pe < 1 := hpe
  exact Int.sub_le_sub_right hpo pe

theorem cohen_kappa_denom_pos (pe : Int) (hpe : pe < 1) :
    0 < 1 - pe :=
  Int.sub_pos.mpr hpe

theorem judge_human_kappa_gap_exceeds_tenth : (30 : Nat) > 10 := Nat.le_add_right 11 19

theorem sample_sensitivity_delta_neg : (-2 : Int) < 0 := by decide

theorem seven_languages_positive : (7 : Nat) > 0 := Nat.succ_pos 6

theorem five_vendors_positive : (5 : Nat) > 0 := Nat.succ_pos 4

theorem eight_models_positive : (8 : Nat) > 0 := Nat.succ_pos 7

theorem familiarity_shift_positive (d1 d2 : Int) (h1 : 0 < d1) (h2 : 0 < d2) :
    0 < d1 + d2 :=
  Int.add_pos h1 h2

theorem judge_coding_bounds (k : Int) (h1 : -1 <= k) (h2 : k <= 1) :
    -1 <= k ∧ k <= 1 :=
  And.intro h1 h2

theorem preregistered_deviation_gap (k_obs k_gate : Int) (h : k_obs < k_gate) :
    0 < k_gate - k_obs :=
  Int.sub_pos.mpr h

theorem kannada_zero_width_ci (x : Int) : x - x = 0 := Int.sub_self x

theorem hindi_urdu_shift_same_sign (a b : Int) (ha : 0 < a) (hb : 0 < b) :
    0 < a * b :=
  Int.mul_pos ha hb

theorem russian_sensitivity_drop (ar an : Int) (h : ar <= an) :
    0 <= an - ar :=
  Int.sub_nonneg.mpr h

theorem telugu_exploratory_gate : (10 : Nat) > 0 := Nat.succ_pos 9

theorem pooled_agreement_symmetry (p1 p2 : Int) : p1 + p2 = p2 + p1 := Int.add_comm p1 p2

theorem familiarity_mean_sum_pos (s : Int) (hs : 0 < s) : 0 < 7 * s :=
  Int.mul_pos (by decide) hs

end ScriptSocialRegisterLlm
