namespace GaiaGiantPlanetExcess

theorem tess_to_control_ratio_exceeds_two : (2 : Nat) * 26 < 70 := Nat.le_add_right 53 17

theorem control_target_ratio_ten : (290 : Nat) * 10 = 2900 := rfl

theorem odds_partition_sum_one (r n : Int) :
    r + n - r = n := by
  rw [Int.add_comm r n, Int.add_sub_cancel]

theorem unconditional_vs_no_isp_amplifies (r p den1 den2 : Int)
    (hp : 0 < p) (hr : 1 < r) (hd : 0 < den2)
    (h1 : den1 = r * (1 - p)) (h2 : den2 = 1 - p * r)
    (hdiff : 1 - p - (1 - p * r) = p * (r - 1)) :
    0 < p * (r - 1) -> den2 < 1 - p := by
  intro _hp
  have _hd := hd
  have _h1 := h1
  have hpos : 0 < p * (r - 1) := Int.mul_pos hp (Int.sub_pos_of_lt hr)
  rw [← hdiff] at hpos
  rw [h2]
  exact Int.lt_of_sub_pos hpos

theorem binary_dilution_strict_above_one (one f : Int) (hf : 0 < f) (hlt : f < one) :
    0 < one - f ∧ one - f < one := by
  have h1 : 0 < one - f := Int.sub_pos_of_lt hlt
  have h2 : one - f < one := by
    have ha : one < one + f := Int.lt_add_of_pos_right one hf
    have hs := Int.sub_lt_sub_right ha f
    rw [Int.add_sub_cancel] at hs
    exact hs
  exact And.intro h1 h2

theorem metric_distance_sq_nonneg (a b c d : Int) :
    0 <= a * a + b * b + c * c + d * d := by
  have sq : forall x : Int, 0 <= x * x := by
    intro x
    match Int.le_total 0 x with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.add_nonneg (Int.add_nonneg (Int.add_nonneg (sq a) (sq b)) (sq c)) (sq d)

theorem control_group_ten_per_target : (10 : Nat) * 290 = 2900 := rfl

theorem detection_count_excess : (7 : Nat) * 10 > 26 := Nat.le_add_right 27 43

theorem log_likelihood_monotone_count (kh kc : Nat) (h : kh <= kc) :
    kh <= kc + 1 :=
  Nat.le_trans h (Nat.le_succ kc)

theorem mass_interval_positive (m_lo m_hi : Nat) (h : m_lo < m_hi) :
    0 < m_hi - m_lo :=
  Nat.sub_pos_of_lt h

theorem astrometric_snr_positive (sig maxs : Int) (hs : sig < maxs) :
    0 < maxs - sig :=
  Int.sub_pos_of_lt hs

theorem control_pool_conservation (kept dropped tot : Nat) (h : kept + dropped = tot) :
    tot - dropped = kept := by
  rw [← h, Nat.add_sub_cancel]

theorem parallax_error_scale (e : Int) :
    e * 1 = e :=
  Int.mul_one e

theorem metallicity_offset_comm (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem semi_major_axis_au_order : (1 : Nat) < 4 := Nat.le_add_right 2 2

theorem target_star_count_pos : (0 : Nat) < 290 := Nat.succ_pos 289

theorem ruwe_cut_monotone (r1 r2 : Int) (h : r1 <= r2) :
    r1 + 0 <= r2 := by
  rw [Int.add_zero]
  exact h

theorem probability_excess_margin (p1 p0 : Int) (h : p0 < p1) :
    0 < p1 - p0 :=
  Int.sub_pos_of_lt h

theorem sub_neptune_partition (nsn nse tot : Nat) (h : nsn + nse = tot) :
    nsn <= tot := by
  rw [← h]
  exact Nat.le_add_right nsn nse

theorem binomial_factor_self_cancel (x : Int) :
    x - x = 0 :=
  Int.sub_self x

end GaiaGiantPlanetExcess
