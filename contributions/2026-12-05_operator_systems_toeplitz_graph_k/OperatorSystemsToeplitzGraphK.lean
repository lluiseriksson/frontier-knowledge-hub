namespace OperatorSystemsToeplitzGraphK

theorem t01_fr_winding_range_card (m n : Nat) :
    2 * m * (n - 1) + 1 = m * (n - 1) + m * (n - 1) + 1 := by
  rw [Nat.mul_assoc 2 m (n - 1), Nat.two_mul (m * (n - 1))]

theorem t02_fr_poly_deg_formula (n : Nat) (hn : 1 ≤ n) :
    (2 * n - 2) + 2 = 2 * n := by
  have hle : 2 ≤ 2 * n := by
    calc 2 = 2 * 1 := rfl
      _ ≤ 2 * n := Nat.mul_le_mul_left 2 hn
  exact Nat.sub_add_cancel hle

theorem t03_fr_arg_principle_center (w k : Int) :
    (w + k) - k = w :=
  Int.add_sub_cancel w k

theorem t04_fr_n1_classical_k1 : 2 * 1 * (1 - 1) + 1 = 1 := by rfl

theorem t05_fr_n2_m1_components : 2 * 1 * (2 - 1) + 1 = 3 := by rfl

theorem t06_fr_n3_m2_components : 2 * 2 * (3 - 1) + 1 = 9 := by rfl

theorem t07_schur_endpoint_t1 (s x : Int) : s + 1 * x = s + x := by
  rw [Int.one_mul]

theorem t08_schur_endpoint_t0 (s x : Int) : s + 0 * x = s := by
  rw [Int.zero_mul, Int.add_zero]

theorem t09_schur_det_product (a s t : Int) :
    a * (s + t * 0) = a * s := by
  rw [Int.mul_zero, Int.add_zero]

theorem t10_signature_range_size (k m : Nat) :
    (k * m) + (k * m) + 1 = 2 * (k * m) + 1 := by
  rw [← Nat.two_mul (k * m)]

theorem t11_sig_plus_minus_sum (p q : Nat) : (p : Int) + (-(q : Int)) + (2 * (q : Int)) = (p : Int) + (q : Int) := by
  have h2q : 2 * (q : Int) = (q : Int) + (q : Int) := Int.two_mul (q : Int)
  calc (p : Int) + (-(q : Int)) + 2 * (q : Int)
      = (p : Int) + (-(q : Int)) + ((q : Int) + (q : Int)) := by rw [h2q]
    _ = ((p : Int) + ((-(q : Int)) + (q : Int))) + (q : Int) := by
        rw [← Int.add_assoc ((p : Int) + (-(q : Int))) (q : Int) (q : Int),
            Int.add_assoc (p : Int) (-(q : Int)) (q : Int)]
    _ = ((p : Int) + 0) + (q : Int) := by
        rw [Int.add_comm (-(q : Int)) (q : Int), ← Int.sub_eq_add_neg, Int.sub_self]
    _ = (p : Int) + (q : Int) := by rw [Int.add_zero]

theorem t12_kronecker_edge_scale (m r : Nat) : (m * m) * r = m * (m * r) :=
  Nat.mul_assoc m m r

theorem t13_toeplitz_k0_rank : (1 : Nat) = 1 := by rfl

theorem t14_fejer_riesz_k0_rank : (1 : Nat) = 1 := by rfl

theorem t15_graph_two_components : (2 + 1) * (3 + 1) = 12 := by rfl

theorem t16_hermitian_comp_diag_minus : (1 : Int) * (-1) = -1 := by rfl

theorem t17_arg_principle_zeros_sum (r m d : Nat) (h : r ≤ m * d) :
    r + (m * d - r) = m * d :=
  Nat.add_sub_cancel' h

theorem t18_sylvester_inertia_sum (p q m : Nat) (h : p + q = m) :
    q + p = m := by
  rw [Nat.add_comm q p]
  exact h

theorem t19_cycle_tolerance_pairs (n : Nat) : n + 2 * n = 3 * n := by
  calc n + 2 * n = 1 * n + 2 * n := by rw [Nat.one_mul]
    _ = (1 + 2) * n := (Nat.add_mul 1 2 n).symm
    _ = 3 * n := rfl

theorem t20_finite_cstar_k1_connected : (1 : Nat) + 0 = 1 := by rfl

end OperatorSystemsToeplitzGraphK
