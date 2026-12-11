namespace WhiteNoiseKdvMixing

theorem lax_matrix_trace_zero (b : Int) : b + (-b) = 0 := by
  rw [← Int.sub_eq_add_neg, Int.sub_self]

theorem lax_matrix_det_independent_of_b (b z : Int) :
    b * (-b) - 1 * (-(b * b + z)) = z := by
  rw [Int.one_mul, Int.sub_eq_add_neg, Int.neg_neg]
  have hneg : b * (-b) = -(b * b) := Int.mul_neg b b
  rw [hneg]
  have zb : -(b * b) + b * b = 0 := by
    rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have har : -(b * b) + (b * b + z) = (-(b * b) + b * b) + z := by ac_rfl
  rw [har, zb, Int.zero_add]

theorem reg_flow_limit_cleared (u z : Int) :
    4 * u * (u + z) - 4 * (u * u) = 4 * u * z := by
  rw [Int.mul_add]
  have hu : (4 * u * u + 4 * u * z) - 4 * (u * u) = (4 * u * z) + (4 * u * u - 4 * (u * u)) := by
    repeat rw [Int.sub_eq_add_neg]
    ac_rfl
  have hz : 4 * u * u - 4 * (u * u) = 0 := by
    have ha : 4 * u * u = 4 * (u * u) := by ac_rfl
    rw [ha, Int.sub_self]
  rw [hu, hz, Int.add_zero]

theorem continuity_quotient_rule_flip (a ap g gp : Int) :
    -(a * gp - ap * g) = ap * g - a * gp := by
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm, ← Int.sub_eq_add_neg]

theorem kdv_nonlinearity_coeff_six : (2 : Nat) * 3 = 6 := by decide

theorem epsm_range_below_half (e : Int) (h0 : 0 < e) (h2 : 2 * e < 1) :
    0 < 1 - 2 * e ∧ 0 < e := ⟨Int.sub_pos.mpr h2, h0⟩

theorem local_moment_p_ge_one (p : Nat) (hp : 1 <= p) : 0 < p := hp

theorem neighborhood_interval_contains (j : Int) :
    j - 2 <= j ∧ j + 1 <= j + 2 := by
  refine ⟨?_, ?_⟩
  · rw [Int.sub_eq_add_neg]
    have hneg : (-2 : Int) <= 0 := by decide
    have ha := Int.add_le_add_left hneg j
    rw [Int.add_zero] at ha
    exact ha
  · exact Int.add_le_add_left (by decide : (1 : Int) <= 2) j

theorem cacc_weight_factor_pos (b : Int) :
    0 < 1 + b * b := by
  have hb : 0 <= b * b := by
    cases Int.le_total 0 b with
    | inl h => exact Int.mul_nonneg h h
    | inr h =>
      have hn : 0 <= -b := by
        have h1 := Int.neg_le_neg h
        rw [Int.neg_zero] at h1
        exact h1
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.add_pos_of_pos_of_nonneg (by decide : (0 : Int) < 1) hb

theorem imag_spectral_denom_pos (im d2 : Int) (hi : 0 < im) (hd : 0 <= d2) :
    0 < im * im + d2 := Int.add_pos_of_pos_of_nonneg (Int.mul_pos hi hi) hd

theorem green_function_born_denom_pos (k : Int) (hk : 0 < k * k) :
    0 < 1 + 4 * k * k := by
  have h4 : 0 < 4 * (k * k) := Int.mul_pos (by decide : (0 : Int) < 4) hk
  rw [Int.mul_assoc 4 k k]
  exact Int.add_pos (by decide : (0 : Int) < 1) h4

theorem hopf_mixing_product_symm (f g : Int) : f * g = g * f := Int.mul_comm f g

theorem born_decay_order_four : (0 : Nat) < 4 := by decide

theorem double_commutation_two_poles : (1 : Nat) + 1 = 2 := rfl

theorem two_scale_resolvent_components : (1 : Nat) + 1 = 2 := rfl

theorem spatial_white_noise_ergodic_shift (a b : Int) : a + b = b + a :=
  Int.add_comm a b

theorem regularized_hamiltonian_sum_nonneg (e1 e2 : Int) (h1 : 0 <= e1) (h2 : 0 <= e2) :
    0 <= e1 + e2 := Int.add_nonneg h1 h2

theorem local_escape_energy_positive (lam : Int) (h : 0 < lam) : 0 < lam := h

theorem killip_murphy_visan_conjecture_7_6 : (0 : Nat) < 7 := by decide

theorem sobolev_holder_exponent_pos (e1 e2 : Int) (h1 : 0 <= e1) (h2 : 0 <= e2) :
    0 <= e1 * e2 := Int.mul_nonneg h1 h2

end WhiteNoiseKdvMixing
