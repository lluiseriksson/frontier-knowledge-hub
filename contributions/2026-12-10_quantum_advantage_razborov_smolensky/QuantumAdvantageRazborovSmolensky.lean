namespace QuantumAdvantageRazborovSmolensky

theorem quantum_advantage_probability_gap : (99 : Nat) * 3 > 2 * 100 := Nat.le_add_right 201 96

theorem mod6_crt_reconstruction_unit_two : (3 : Nat) % 2 = 1 := rfl

theorem mod6_crt_reconstruction_unit_three : (4 : Nat) % 3 = 1 := rfl

theorem cyclic_shift_inverse_six (r : Nat) (hr : r <= 6) :
    r + (6 - r) = 6 := by
  rw [Nat.add_comm]
  exact Nat.sub_add_cancel hr

theorem heralding_set_nonempty (k : Nat) :
    0 < k + 1 :=
  Nat.succ_pos k

theorem prime_modulus_at_least_two (p : Nat) (hp : 2 <= p) :
    0 < p - 1 :=
  Nat.sub_pos_of_lt hp

theorem relation_problem_check_bound (good total : Nat) (h : good <= total) :
    0 <= total - good := by
  have _h := h
  exact Nat.zero_le (total - good)

theorem matrix_six_columns_positive : (6 : Nat) * 1 = 6 := rfl

theorem circuit_depth_constant_step (d : Nat) :
    d < d + 1 :=
  Nat.lt_succ_self d

theorem good_row_constancy_diff (m0 m1 : Int) (h : m0 = m1) :
    m0 - m1 = 0 := by
  rw [h, Int.sub_self]

theorem threshold_noise_positive (p : Int) (hp : 0 < p) :
    0 < p + 0 := by
  rw [Int.add_zero]
  exact hp

theorem razborov_smolensky_mod6_split : (2 : Nat) * 3 = 6 := rfl

theorem error_probability_complement (p : Int) :
    p + (1 - p) = 1 := by
  rw [Int.sub_eq_add_neg, Int.add_comm 1 (-p)]
  have har : p + (-p + 1) = (p + -p) + 1 := (Int.add_assoc p (-p) 1).symm
  have zp : p + -p = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [har, zp, Int.zero_add]

theorem qnc0_gate_fanin_two : (1 : Nat) + 1 = 2 := rfl

theorem trial_repetition_monotone (t1 t2 : Nat) (h : t1 <= t2) :
    t1 <= t2 + 1 :=
  Nat.le_trans h (Nat.le_succ t2)

theorem advice_qubit_count_comm (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem lattice_2d_local_area (w h : Nat) (hw : 0 < w) (hh : 0 < h) :
    0 < w * h :=
  Nat.mul_pos hw hh

theorem classical_circuit_size_assoc (s1 s2 s3 : Nat) :
    (s1 + s2) + s3 = s1 + (s2 + s3) :=
  Nat.add_assoc s1 s2 s3

theorem modp_degree_bound (d n : Nat) (h : d <= n) :
    d * 1 <= n * 1 := by
  rw [Nat.mul_one, Nat.mul_one]
  exact h

theorem parity_shift_cancel (x s : Int) :
    (x + s) - s = x :=
  Int.add_sub_cancel x s

end QuantumAdvantageRazborovSmolensky
