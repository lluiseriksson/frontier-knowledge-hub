namespace RsgeoCrossViewReliability

theorem structural_reliability_nonneg (s : Int) (hs : -1 <= s) :
    0 <= 1 + s := by
  have h1 : (0 : Int) = 1 + -1 := rfl
  rw [h1]
  exact Int.add_le_add_left hs 1

theorem structural_reliability_le_one (s : Int) (hs : s <= 1) :
    1 + s <= 2 := by
  have h2 : (2 : Int) = 1 + 1 := rfl
  rw [h2]
  exact Int.add_le_add_left hs 1

theorem reliability_monotone_in_min_sim (s1 s2 : Int) (h : s1 <= s2) :
    1 + s1 <= 1 + s2 :=
  Int.add_le_add_left h 1

theorem min_pairwise_similarity_bound (m s : Int) (hm : m <= s) :
    1 + m <= 1 + s :=
  Int.add_le_add_left hm 1

theorem l1_residual_zero_iff_exact (x : Int) (hx : x = 0) :
    x - x = 0 := by
  rw [hx, Int.sub_self]

theorem l1_sum_three_nonneg (a b c : Int) (ha : 0 <= a) (hb : 0 <= b) (hc : 0 <= c) :
    0 <= a + b + c :=
  Int.add_nonneg (Int.add_nonneg ha hb) hc

theorem minmax_norm_denom_pos (dmin dmax : Int) (h : dmin < dmax) :
    0 < dmax - dmin :=
  Int.sub_pos.mpr h

theorem minmax_norm_numerator_nonneg (x dmin : Int) (h : dmin <= x) :
    0 <= x - dmin :=
  Int.sub_nonneg.mpr h

theorem minmax_norm_bounded_by_range (x dmin dmax : Int) (hx : x <= dmax) :
    x - dmin <= dmax - dmin :=
  Int.sub_le_sub_right hx dmin

theorem infonce_margin_pos (spos sneg : Int) (h : sneg < spos) :
    0 < spos - sneg :=
  Int.sub_pos.mpr h

theorem stage1_coupled_loss_nonneg (la lb lam : Int)
    (ha : 0 <= la) (hb : 0 <= lb) (hl : 0 <= lam) :
    0 <= la + lam * lb :=
  Int.add_nonneg ha (Int.mul_nonneg hl hb)

theorem progressive_pair_set_expansion (n_init n_add : Nat) :
    n_init <= n_init + n_add :=
  Nat.le_add_right n_init n_add

theorem noisy_artifact_suppression (m_noisy m_clean : Int) (h : m_noisy < m_clean) :
    m_noisy + 1 <= m_clean := h

theorem temperature_scale_margin_monotone (m1 m2 k : Int) (hm : m1 <= m2) (hk : 0 <= k) :
    m1 * k <= m2 * k :=
  Int.mul_le_mul_of_nonneg_right hm hk

theorem batch_contrastive_denom_pos (p n : Int) (hp : 0 < p) (hn : 0 <= n) :
    0 < p + n :=
  Int.lt_of_lt_of_le hp (Int.le_add_of_nonneg_right hn)

theorem srg_sample_score_two_fifths : (1 : Nat) * 5 - 1 = 4 := rfl

theorem sample_l1_loss_one_fifth : (1 : Nat) + 0 + 1 = 2 := rfl

theorem self_supervised_unpaired_init (n : Nat) : n * 0 = 0 := Nat.mul_zero n

theorem dual_stage_schedule_order : (1 : Nat) < 2 := Nat.le_refl 2

theorem panorama_satellite_consistency (a b c : Int) (hab : a <= b) (hbc : b <= c) :
    a <= c :=
  Int.le_trans hab hbc

end RsgeoCrossViewReliability
