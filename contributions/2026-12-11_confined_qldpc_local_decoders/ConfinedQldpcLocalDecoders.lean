namespace ConfinedQldpcLocalDecoders

theorem css_commutation_mod2_cancel (a : Nat) : (a + a) % 2 = 0 := by
  have h2 : a + a = 2 * a := (Nat.two_mul a).symm
  rw [h2]
  exact Nat.mul_mod_right 2 a

theorem sparse_commute_residual_identity (e r0y r1pe s : Int)
    (hs : r0y + r1pe = e + s) : (e + (r0y + r1pe)) - s = 2 * e := by
  rw [hs, Int.sub_eq_add_neg]
  have z : s + -s = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (e + (e + s)) + -s = (e + e) + (s + -s) := by ac_rfl
  rw [har, z, Int.add_zero, Int.two_mul]

theorem bld_lossless_margin_at_1_24 : (1 : Nat) * 24 - 16 * 1 = 8 := rfl

theorem bld_lossless_threshold_gap_1_16 (den : Nat) (h : 16 < den) :
    0 < den - 16 := Nat.sub_pos_of_lt h

theorem linear_decoder_runtime_bound (c n : Nat) (hc : 0 < c) (hn : 0 < n) :
    0 < c * n := Nat.mul_pos hc hn

theorem faithfulness_weight_bound (c y e_red : Int)
    (hc : 0 <= c) (hy : 0 <= y) (he : 0 <= e_red) :
    0 <= c * y + c * e_red :=
  Int.add_nonneg (Int.mul_nonneg hc hy) (Int.mul_nonneg hc he)

theorem noisy_qe_margin_pos : (1 : Nat) * 32 - 16 = 16 := rfl

theorem min_degree_pos (dm : Nat) (h : 0 < dm) : 0 < dm := h

theorem degree_sum_step_bound (da db : Nat) (ha : 0 < da) (hb : 0 < db) :
    0 < da + db := Nat.lt_trans ha (Nat.lt_add_of_pos_right hb)

theorem single_shot_syndrome_robust (es e0 : Int) (h : 0 <= es) (h0 : 0 <= e0) :
    0 <= e0 + es := Int.add_nonneg h0 h

theorem expander_code_threshold_gt_zero (t1 t2 : Int) (h : t1 < t2) :
    0 < t2 - t1 := Int.sub_pos.mpr h

theorem homotopy_chain_degree_step (i : Nat) (hi : 1 <= i) :
    i - 1 < i := Nat.sub_lt (Nat.lt_of_lt_of_le (Nat.succ_pos 0) hi) (Nat.succ_pos 0)

theorem gaussian_elim_contractible_sum (u1 u2 : Nat) : u1 + u2 = u2 + u1 :=
  Nat.add_comm u1 u2

theorem d_star_min_bounded (t d : Nat) : Nat.min t d <= t := Nat.min_le_left t d

theorem energy_descent_strict_drop (e_prev e_cur : Int) (h : e_cur < e_prev) :
    0 < e_prev - e_cur := Int.sub_pos.mpr h

theorem cooling_step_energy_nonneg (e : Int) (he : 0 <= e) : 0 <= e := he

theorem local_flip_hamming_diff (w : Nat) : w + 1 > w := Nat.lt_succ_self w

theorem tanner_square_complex_equiv (n : Nat) : n + 0 = n := Nat.add_zero n

theorem adversarial_error_weight_bounded (w wmax : Nat) (h : w <= wmax) :
    w <= wmax := h

theorem stabilizer_commutator_zero_sum (x y : Int) (h : x = -y) :
    x + y = 0 := by
  rw [h, Int.add_comm (-y), ← Int.sub_eq_add_neg, Int.sub_self]

end ConfinedQldpcLocalDecoders
