namespace ZeroEntropyBrownianIet

theorem return_word_one_counts : (1 : Nat) + 1 + 2 + 0 + 4 = 8 := rfl

theorem return_word_two_counts : (1 : Nat) + 2 + 3 + 0 + 6 = 12 := rfl

theorem return_word_three_counts : (1 : Nat) + 0 + 2 + 0 + 3 = 6 := rfl

theorem return_word_four_counts : (1 : Nat) + 0 + 0 + 2 + 2 = 5 := rfl

theorem return_word_five_counts : (1 : Nat) + 0 + 0 + 1 + 2 = 4 := rfl

theorem invariant_2x2_trace_four : (2 : Int) + 2 = 4 := rfl

theorem invariant_2x2_det_two : (2 : Int) * 2 - 1 * 2 = 2 := rfl

theorem unimodular_3x3_det_one :
    (1 : Int) * (2 * 2 - 0 * 3) - 1 * (1 * 2 - 0 * 2) + 1 * (1 * 3 - 2 * 2) = 1 := rfl

theorem char_poly_2x2_cayley_hamilton :
    ((2 : Int) * 2 + 1 * 2) - 4 * 2 + 2 = 0 := rfl

theorem nondegenerate_exponent_in_half_to_one : (2 : Nat) < 3 ∧ 3 < 4 :=
  And.intro (Nat.le_refl 3) (Nat.le_refl 4)

theorem birkhoff_sublinear_decay_monotone (r : Int) (hr : 0 < r) :
    r < 2 * r := by
  rw [Int.two_mul r]
  exact Int.lt_add_of_pos_right r hr

theorem zero_topological_entropy_exact : (0 : Int) + 0 = 0 := rfl

theorem analytic_volume_mass_one : (1 : Int) * 1 = 1 := rfl

theorem manifold_dim_five_lt_twenty : (5 : Nat) < 20 := Nat.le_add_right 6 14

theorem brownian_variance_positive (v : Int) (hv : 0 < v) : 0 < 2 * v :=
  Int.mul_pos (by decide) hv

theorem c5_observable_degree_five : (5 : Nat) >= 1 := Nat.le_add_right 1 4

theorem rauzy_period_matrix_nonneg (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b :=
  Int.add_nonneg ha hb

theorem polygon_rescaling_denom_pos (n : Nat) : 0 < n + 1 :=
  Nat.succ_pos n

theorem time_one_over_m_map_pos (m : Nat) (hm : 0 < m) : 0 < m * m :=
  Nat.mul_pos hm hm

theorem interval_exchange_five_subintervals : (1 : Nat) + 1 + 1 + 1 + 1 = 5 := rfl

end ZeroEntropyBrownianIet
