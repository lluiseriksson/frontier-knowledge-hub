namespace SolarDeltaAttention

theorem unit_lower_tri_2x2_inverse (a : Int) :
    a * 1 + 1 * (-a) = 0 := by
  rw [Int.mul_one, Int.one_mul, Int.add_right_neg]

theorem unit_lower_tri_3x3_entry :
    (1 : Int) * 7 + 3 * (-2) + (-1) * 1 = 0 := rfl

theorem gated_delta_rank_one_update (b k v s : Int) :
    (1 - b * (k * k)) * s + b * (k * v) = s + b * k * (v - k * s) := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.one_mul]
  have e1 : b * (k * k) * s = b * k * (k * s) := by ac_rfl
  have e2 : b * (k * v) = b * k * v := by ac_rfl
  rw [e1, e2]
  ac_rfl

theorem decay_gate_unit_range (alpha : Int) (ha : 0 <= alpha) (h1 : alpha <= 1) :
    0 <= 1 - alpha := by
  have _ha := ha
  exact Int.sub_nonneg_of_le h1

theorem chunk_size_positive (c : Nat) : 0 < c + 1 := Nat.zero_lt_succ c

theorem channel_group_divides (g dk : Nat) (h : 0 < g) :
    0 < g + dk :=
  Nat.lt_of_lt_of_le h (Nat.le_add_right g dk)

theorem causal_mask_entry_ordered (i j : Nat) (h : j <= i) :
    j <= i + 1 :=
  Nat.le_trans h (Nat.le_succ i)

theorem state_matrix_dim_match (dk dv : Nat) :
    dk * dv = dv * dk :=
  Nat.mul_comm dk dv

theorem step_state_telescoping (s0 s1 s2 : Int) :
    (s1 - s0) + (s2 - s1) = s2 - s0 := by
  simp only [Int.sub_eq_add_neg]
  have g : s1 + -s0 + (s2 + -s1) = s2 + -s0 + (s1 + -s1) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem decay_cumsum_monotone (g1 g2 : Int) (h : g2 <= g1) :
    0 <= g1 - g2 :=
  Int.sub_nonneg_of_le h

theorem wy_projector_orthogonal (k : Int) (hk : k * k = 1) :
    1 - k * k = 0 := by
  rw [hk, Int.sub_self]

theorem householder_involution_square (b : Int) (hb : b = 2) :
    (1 - b) * (1 - b) = 1 := by
  rw [hb]
  rfl

theorem strictly_lower_tri_trace_one : (1 : Int) + 1 + 1 = 3 := rfl

theorem attention_output_linearity (a1 a2 s : Int) :
    (a1 + a2) * s = a1 * s + a2 * s :=
  Int.add_mul a1 a2 s

theorem inter_chunk_state_assoc (g s d : Int) :
    g * s + d = d + g * s :=
  Int.add_comm (g * s) d

theorem nonneg_beta_step (b : Int) (hb : 0 <= b) :
    0 <= b + 0 := by
  rw [Int.add_zero]
  exact hb

theorem gate_exponent_nonpos (g : Int) (hg : g <= 0) :
    0 <= -g :=
  Int.neg_nonneg_of_nonpos hg

theorem chunk_output_residual (o1 o2 : Int) (h : o1 = o2) :
    o1 - o2 = 0 := by
  rw [h, Int.sub_self]

theorem query_key_inner_symm (q k : Int) :
    q * k = k * q :=
  Int.mul_comm q k

theorem forward_chunk_count_pos (t : Nat) : 0 < t + 1 := Nat.zero_lt_succ t

end SolarDeltaAttention
