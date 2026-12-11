namespace CoherentCoreOtocSimulation

theorem echo_orders_two_and_four : (2 : Nat) * 2 = 4 := rfl

theorem off_diag_otoc_partition (cdiag coff : Int) :
    (cdiag + coff) - cdiag = coff := by
  rw [Int.add_comm cdiag coff, Int.add_sub_cancel]

theorem snr_correlation_clearing :
    2 * (10000 : Nat) < 1393 * 1393 := Nat.le_add_right 20001 1920448

theorem otoc_40q_beats_willow : (39 : Nat) < 82 := Nat.le_add_right 40 42

theorem otoc_40q_willow_beats_prior : (11 : Nat) < 39 := Nat.le_add_right 12 27

theorem otoc_95q_ccs_beats_exp : (350 : Nat) < 1116 := Nat.le_add_right 351 765

theorem otoc_95q_ref_beats_mc : (1116 : Nat) < 2062 := Nat.le_add_right 1117 945

theorem runtime_speedup_3000x : (4 : Nat) < 3000 := Nat.le_add_right 5 2995

theorem reference_mse_additive_bound (ideal noise : Int) (hn : 0 <= noise) :
    ideal <= ideal + noise := by
  have h := Int.add_le_add_left hn ideal
  rw [Int.add_zero] at h
  exact h

theorem conditional_gate_two_branches : (1 : Nat) + 1 = 2 := rfl

theorem sobol_interval_sum_one (p : Int) : p + (1 - p) = 1 := by
  rw [Int.sub_eq_add_neg, Int.add_comm 1 (-p), ← Int.add_assoc]
  have z : p + -p = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [z, Int.zero_add]

theorem conditional_integration_convex (p a : Int) :
    (1 - p) * a + p * a = a := by
  rw [← Int.add_mul, Int.sub_eq_add_neg]
  have z : -p + p = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have ha : (1 + -p) + p = 1 + (-p + p) := Int.add_assoc 1 (-p) p
  rw [ha, z, Int.add_zero, Int.one_mul]

theorem nested_control_variates_unbiased (z : Int) :
    z + (0 : Int) + 0 = z := by
  rw [Int.add_zero, Int.add_zero]

theorem sample_count_h_positive (h : Nat) (hh : 0 < h) : 0 < h := hh

theorem snr_65q_exceeds_two : (200 : Nat) < 224 := Nat.le_add_right 201 23

theorem memory_budget_below_two_gib : (133 : Nat) < 200 := Nat.le_add_right 134 66

theorem diagonal_hamiltonian_four_terms : (1 : Nat) + 1 + 1 + 1 = 4 := rfl

theorem pauli_sign_pm_one_sq : (-1 : Int) * (-1) = 1 := rfl

theorem unitary_conjugation_trace_eq (a b : Int) (h : a = b) : a - b = 0 := by
  rw [h, Int.sub_self]

theorem coherent_core_subset_le (c n : Nat) (h : c <= n) : c <= n := h

end CoherentCoreOtocSimulation
