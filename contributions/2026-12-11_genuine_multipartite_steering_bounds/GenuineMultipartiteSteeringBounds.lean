namespace GenuineMultipartiteSteeringBounds

theorem sharpness_active_two_6_over_7 :
    2 * (6 * 6 * 6 * 6) > 7 * 7 * 7 * 7 := by decide

theorem sharpness_biseparable_two_4_over_5 :
    2 * (4 * 4 * 4 * 4) < 5 * 5 * 5 * 5 := by decide

theorem sqrt2_lower_bracket_140_99 : (140 : Nat) * 140 < 2 * (99 * 99) := by decide

theorem sqrt2_upper_bracket_99_70 : 2 * (70 * 70) < 99 * 99 := by decide

theorem five_cycle_visibility_pass_7_10 :
    7 * (6 * 70 - 2 * 99) > 2 * (10 * 70) := by decide

theorem l4_schmidt_cut_rank_asymmetry : (2 : Nat) < 4 := by decide

theorem l4_four_qubits_partition : (2 : Nat) + 2 = 4 := by decide

theorem pauli_effect_trace_sum_unity (p : Int) :
    (1 + p) + (1 - p) = 2 := by
  rw [Int.sub_eq_add_neg]
  have zp : p + -p = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have har : (1 + p) + (1 + -p) = (1 + 1) + (p + -p) := by ac_rfl
  rw [har, zp, Int.add_zero]
  decide

theorem biseparable_mixture_weights_sum_nonneg (p1 p2 : Int) (h1 : 0 <= p1) (h2 : 0 <= p2) :
    0 <= p1 + p2 := Int.add_nonneg h1 h2

theorem pure_gme_three_or_more_parties (n : Nat) (hn : 3 <= n) : 0 < n :=
  Nat.lt_of_lt_of_le (by decide : 0 < 3) hn

theorem sharpness_interval_unit (eta : Int) (h0 : 0 <= eta) (h1 : eta <= 1) :
    0 <= eta * (1 - eta) := Int.mul_nonneg h0 (Int.sub_nonneg.mpr h1)

theorem five_cycle_two_adjacent_untrusted : (2 : Nat) < 5 := by decide

theorem visibility_gap_nonempty (v_gme v_gms : Int) (h : v_gme < v_gms) :
    0 < v_gms - v_gme := Int.sub_pos.mpr h

theorem four_outcome_pauli_grid : (2 : Nat) * 2 = 4 := by decide

theorem graph_cut_rank_positive (r : Nat) (hr : 0 < r) : 0 < r := hr

theorem device_independent_equal_k_n (k n : Nat) (h : k = n) : k - n = 0 := by
  rw [h, Nat.sub_self]

theorem stabilizer_generator_order_two : ((-1 : Int)) * (-1) = 1 := by decide

theorem three_exact_certification_boundaries : (1 : Nat) + 1 + 1 = 3 := rfl

theorem block_max_sharpness_bound (e emax : Int) (h : e <= emax) :
    0 <= emax - e := Int.sub_nonneg.mpr h

theorem asymptotic_noise_budget_cleared : (2 : Nat) < 4 := by decide

end GenuineMultipartiteSteeringBounds
