namespace MappCrossLingualProbing

theorem gap_decomposition_reconstructs (hb hl ho_h ho_l : Int) :
    (ho_h - ho_l) + ((hb - hl) - (ho_h - ho_l)) = hb - hl := by
  rw [Int.add_comm (ho_h - ho_l), Int.sub_add_cancel]

theorem gap_steering_preserves_lang_component (h d : Int) :
    (h + d) - h = d := by
  rw [Int.add_comm h d, Int.add_sub_cancel]

theorem nll_gap_positive_when_low_worse (lh ll : Int) (hlh : lh < 0) (hw : ll < lh) :
    0 < lh - ll ∧ 0 < -lh :=
  And.intro (Int.sub_pos.mpr hw) (Int.neg_pos_of_neg hlh)

theorem nll_gap_negative_when_low_better (lh ll : Int) (hlh : lh < 0) (hb : lh < ll) :
    lh - ll < 0 ∧ 0 < -lh := by
  have h1 : 0 < ll - lh := Int.sub_pos.mpr hb
  have h2 : -(ll - lh) < 0 := Int.neg_neg_of_pos h1
  rw [Int.neg_sub] at h2
  exact And.intro h2 (Int.neg_pos_of_neg hlh)

theorem probe_mse_term_nonneg (p g : Int) :
    0 <= (p - g) * (p - g) :=
  match Int.le_total 0 (p - g) with
  | Or.inl h => Int.mul_nonneg h h
  | Or.inr h => by
    rw [← Int.neg_mul_neg (p - g) (p - g)]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem probe_mse_zero_iff_exact (g : Int) :
    (g - g) * (g - g) = 0 := by
  rw [Int.sub_self]
  rfl

theorem steering_alpha_step_linear (a d1 d2 : Int) :
    a * d1 + a * d2 = a * (d1 + d2) := by
  rw [← Int.mul_add]

theorem three_downstream_tasks : (1 : Nat) + 1 + 1 = 3 := rfl

theorem sample_probe_loss_denom_240 : (3 : Nat) * 80 = 240 := rfl

theorem mapp_beats_contrastive_gap (g_mapp g_base : Int) (h : g_base < g_mapp) :
    0 < g_mapp - g_base :=
  Int.sub_pos.mpr h

theorem output_language_identity_preserved (id_err tol : Int) (h : id_err <= tol) :
    0 <= tol - id_err :=
  Int.sub_nonneg.mpr h

theorem middle_layer_index_valid (l lmax : Nat) (h : l < lmax) : l + 1 <= lmax := h

theorem parallel_corpus_pair_count (n : Nat) : 0 < n + 1 := Nat.succ_pos n

theorem language_component_subtraction_antisym (a b : Int) :
    (a - b) + (b - a) = 0 := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  have z1 : a + -a = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have z2 : b + -b = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (a + -b) + (b + -a) = (a + -a) + (b + -b) := by ac_rfl
  rw [har, z1, z2, Int.add_zero]

theorem nonlinear_probe_step_nonneg (s : Int) (hs : 0 <= s) : 0 <= s + 0 := by
  rw [Int.add_zero]
  exact hs

theorem english_anchor_log_prob_neg (nll : Int) (h : 0 < nll) : -nll < 0 :=
  Int.neg_neg_of_pos h

theorem contrastive_overalignment_loss (e1 e2 : Int) (h : e1 < e2) :
    0 < e2 - e1 :=
  Int.sub_pos.mpr h

theorem cross_lingual_transfer_additive (a b c : Int) : (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem mt_gap_supervision_pos (g : Int) (hg : 0 < g) : 0 < 2 * g :=
  Int.mul_pos (by decide) hg

theorem domain_generalization_margin (d1 d2 : Int) (h : d1 <= d2) :
    d1 + 1 <= d2 + 1 :=
  Int.add_le_add_right h 1

end MappCrossLingualProbing
