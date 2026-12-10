namespace SmeCyberResilienceSem

theorem sme_sample_size_158 : (158 : Nat) > 100 := Nat.le_add_right 101 57

theorem indirect_effect_positive (b w m c : Int)
    (hb : 0 < b) (hw : 0 <= w) (hm : 0 <= m) (hc : 0 < c) :
    0 < c * (b + w * m) :=
  Int.mul_pos hc (Int.lt_of_lt_of_le hb (Int.le_add_of_nonneg_right (Int.mul_nonneg hw hm)))

theorem moderation_increases_indirect (b w m1 m2 c : Int)
    (hw : 0 <= w) (hm : m1 <= m2) (hc : 0 <= c) :
    c * (b + w * m1) <= c * (b + w * m2) :=
  Int.mul_le_mul_of_nonneg_left
    (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hm hw) b) hc

theorem total_effect_decomposition (d b_tot c : Int) :
    (d + b_tot * c) - d = b_tot * c := by
  rw [Int.add_comm d (b_tot * c), Int.add_sub_cancel]

theorem interaction_effect_gap (c w m1 m2 : Int) :
    c * (w * m2) - c * (w * m1) = c * w * (m2 - m1) := by
  rw [← Int.mul_sub, ← Int.mul_sub, Int.mul_assoc]

theorem r_squared_numerator_le_sst (ssr sse : Int) (hs : 0 <= sse) :
    ssr <= ssr + sse :=
  Int.le_add_of_nonneg_right hs

theorem r_squared_nonneg (ssr : Int) (hs : 0 <= ssr) :
    0 <= ssr + 0 := by
  rw [Int.add_zero]
  exact hs

theorem sst_anova_partition (ssr sse : Int) : ssr + sse - ssr = sse := by
  rw [Int.add_comm ssr sse, Int.add_sub_cancel]

theorem cb_sem_df_sample_12 : (12 : Nat) * 13 / 2 - 34 = 44 := rfl

theorem cb_sem_df_sample_16 : (16 : Nat) * 17 / 2 - 48 = 88 := rfl

theorem cb_sem_df_sample_20 : (20 : Nat) * 21 / 2 - 62 = 148 := rfl

theorem cb_sem_df_positive (m q : Int) (h : q < m) : 0 < m - q :=
  Int.sub_pos.mpr h

theorem cmindf_ratio_under_three (chi2 df : Int) (h : chi2 < 3 * df) :
    0 < 3 * df - chi2 :=
  Int.sub_pos.mpr h

theorem ai_resilience_path_pos : (2 : Nat) * 4 > 0 := Nat.succ_pos 7

theorem dsi_resilience_path_pos : (7 : Nat) * 10 > 0 := Nat.succ_pos 69

theorem digital_culture_moderator_nonneg (dc : Int) (h : 0 <= dc) : 0 <= dc * 1 := by
  rw [Int.mul_one]
  exact h

theorem institutional_support_monotone (is1 is2 : Int) (h : is1 <= is2) :
    is1 + 1 <= is2 + 1 :=
  Int.add_le_add_right h 1

theorem mediation_bootstrap_ci_ordered (lo med hi : Int) (h1 : lo <= med) (h2 : med <= hi) :
    lo <= hi :=
  Int.le_trans h1 h2

theorem cross_sectional_sample_split (n1 n2 : Nat) (h : n1 + n2 = 158) :
    n1 <= 158 := by
  rw [← h]
  exact Nat.le_add_right n1 n2

theorem inclusive_growth_weights_sum : (63 : Nat) + 37 = 100 := rfl

end SmeCyberResilienceSem
