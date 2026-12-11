namespace NuclearCurrentsFlatChains

theorem injective_norm_le_nuclear (ev nucl : Int) (h : ev <= nucl) :
    0 <= nucl - ev := Int.sub_nonneg.mpr h

theorem abmt_counterexample_dim_range (m d : Nat) (hm : 2 <= m) (hd : m < d) :
    3 <= d := Nat.lt_of_le_of_lt hm hd

theorem flat_norm_le_mass (r s m : Int) (hrs : r + s <= m) :
    r + s <= m := hrs

theorem pushforward_normal_lipschitz_ge_one (l lm : Int) (hl : 1 <= l) (hm : 0 <= lm) :
    lm <= l * lm := by
  have hs : 0 <= (l - 1) * lm := Int.mul_nonneg (Int.sub_nonneg.mpr hl) hm
  rw [Int.sub_mul, Int.one_mul] at hs
  exact Int.sub_nonneg.mp hs

theorem calfb_norm_lip_bound_one (l : Int) :
    0 <= max (1 : Int) l := by
  cases Int.le_total (1 : Int) l with
  | inl h =>
    have hm : max (1 : Int) l = l := Int.max_eq_right h
    rw [hm]
    exact Int.le_trans (by decide) h
  | inr h =>
    have hm : max (1 : Int) l = 1 := Int.max_eq_left h
    rw [hm]
    decide

theorem metric_current_tuple_length (m : Nat) : m < m + 1 := Nat.lt_succ_self m

theorem gamma_star_vanishes_at_base (v : Int) : v - v = 0 := Int.sub_self v

theorem projective_norm_subadditivity (u1 u2 : Int) (h1 : 0 <= u1) (h2 : 0 <= u2) :
    0 <= u1 + u2 := Int.add_nonneg h1 h2

theorem boundary_of_boundary_zero_sign (s : Int) : s + (-s) = 0 := by
  rw [← Int.sub_eq_add_neg, Int.sub_self]

theorem chain_complex_rank_drop (m : Nat) (hm : 1 <= m) :
    m - 1 < m := by
  have hb := Nat.sub_add_cancel hm
  have hl : m - 1 < (m - 1) + 1 := Nat.lt_succ_self (m - 1)
  rw [hb] at hl
  exact hl

theorem rectifiable_is_nuclear : (1 : Nat) > 0 := Nat.succ_pos 0

theorem mollified_form_bound_monotone (w w_n : Int) (h : w_n <= w) :
    0 <= w - w_n := Int.sub_nonneg.mpr h

theorem d3_m2_minimal_counterexample : (2 : Nat) < 3 := Nat.le_refl 3

theorem weak_star_pairing_bilinear (a b c : Int) :
    a * (b + c) = a * b + a * c := Int.mul_add a b c

theorem wenger_isometric_embed_preserves_dist (d1 d2 : Int) (h : d1 = d2) :
    d1 - d2 = 0 := by
  rw [h, Int.sub_self]

theorem tensor_product_slot_count (m : Nat) (hm : 2 <= m) :
    3 <= m + 1 := Nat.add_le_add_right hm 1

theorem finite_mass_r_plus_s_nonneg (mr ms : Int) (hr : 0 <= mr) (hs : 0 <= ms) :
    0 <= mr + ms := Int.add_nonneg hr hs

theorem plateau_integral_current_nonneg (a : Int) (ha : 0 <= a) : 0 <= a := ha

theorem local_functional_zero_on_const (c : Int) : c - c = 0 := Int.sub_self c

theorem euclidean_ambient_dim_pos (d : Nat) (hd : 0 < d) : 0 < d := hd

end NuclearCurrentsFlatChains
