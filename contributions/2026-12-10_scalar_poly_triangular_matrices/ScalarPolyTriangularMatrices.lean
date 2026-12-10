namespace ScalarPolyTriangularMatrices

theorem jordan_block_two_sq_zero (c : Int) :
    (0 * c + c * 0) = 0 := by
  rw [Int.zero_mul, Int.mul_zero, Int.add_zero]

theorem upper_triangular_mul_upper (a b c b2 c2 : Int) :
    a * b2 + c * 0 + (0 * c2 + b * 0) = a * b2 := by
  rw [Int.mul_zero, Int.zero_mul, Int.mul_zero, Int.add_zero, Int.add_zero, Int.add_zero]

theorem dual_number_eval_off_diag (a c fp : Int) :
    a + fp * c - a = fp * c := by
  rw [Int.add_comm a (fp * c), Int.add_sub_cancel]

theorem ut2_null_ideal_degree : (3 : Nat) * 2 = 6 := rfl

theorem scalar_perm_proportion_exponent (n q : Nat) (h : 2 <= n) :
    n * q - (n - 2) * q = 2 * q := by
  rw [← Nat.sub_mul, Nat.sub_sub_self h]

theorem unit_valued_proportion_exponent (n q : Nat) (h : 1 <= n) :
    n * q - (n - 1) * q = 1 * q := by
  rw [← Nat.sub_mul, Nat.sub_sub_self h]

theorem polynomial_composition_assoc (a b c : Int) :
    (a * b) * c = a * (b * c) :=
  Int.mul_assoc a b c

theorem utn_cardinality_dim (n : Nat) (hn : 1 <= n) :
    n * (n + 1) - n = n * n := by
  have _hn := hn
  rw [Nat.mul_add, Nat.mul_one, Nat.add_sub_cancel]

theorem frobenius_trace_preserved (t1 t2 : Int) :
    t1 + t2 = t2 + t1 :=
  Int.add_comm t1 t2

theorem nonvanishing_derivative_criterion (d : Int) (hd : 0 < d) :
    0 < d * 1 := by
  rw [Int.mul_one]
  exact hd

theorem multivariate_null_power (k n : Nat) (hk : 1 <= k) (hn : 1 <= n) :
    1 <= k * n :=
  Nat.mul_pos hk hn

theorem finite_field_order_ge_two (q : Nat) (hq : 2 <= q) :
    0 < q - 1 :=
  Nat.sub_pos_of_lt hq

theorem triangular_diagonal_product (d1 d2 d3 : Int) :
    (d1 * d2) * d3 = d1 * (d2 * d3) :=
  Int.mul_assoc d1 d2 d3

theorem algebraic_evaluation_commute (fg gf : Int) (h : fg = gf) :
    fg - gf = 0 := by
  rw [h, Int.sub_self]

theorem null_ideal_ring_sum (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem identity_matrix_left_unit (x : Int) :
    1 * x = x :=
  Int.one_mul x

theorem matrix_ring_exponent_monotone (n1 n2 : Nat) (h : n1 <= n2) :
    n1 <= n2 + 1 :=
  Nat.le_trans h (Nat.le_succ n2)

theorem strict_upper_ideal_dim (n : Nat) (hn : 0 < n) :
    n - 1 < n :=
  Nat.sub_lt hn (Nat.succ_pos 0)

theorem canonical_rep_coeff_step (k : Nat) :
    0 < k + 1 :=
  Nat.succ_pos k

theorem ring_hom_additive_preserve (x y z : Int) :
    x * (y + z) = x * y + x * z :=
  Int.mul_add x y z

end ScalarPolyTriangularMatrices
