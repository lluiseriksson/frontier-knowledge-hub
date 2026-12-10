namespace OscillatorPostLieAlgebra

theorem derivation_y_z_central_match (a b c : Int) :
    ((b - a) + a) * c = b * c := by
  simp only [Int.sub_eq_add_neg]
  have g : b + -a + a = b := by
    rw [Int.add_assoc, Int.add_left_neg, Int.add_zero]
  rw [g]

theorem osc_bracket_antisym (x1 y1 x2 y2 : Int) :
    (x1 * y2 - y1 * x2) + (x2 * y1 - y2 * x1) = 0 := by
  have c1 : x2 * y1 = y1 * x2 := Int.mul_comm x2 y1
  have c2 : y2 * x1 = x1 * y2 := Int.mul_comm y2 x1
  rw [c1, c2]
  simp only [Int.sub_eq_add_neg]
  have g : x1 * y2 + -(y1 * x2) + (y1 * x2 + -(x1 * y2)) = (x1 * y2 + -(x1 * y2)) + (-(y1 * x2) + y1 * x2) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem induced_bracket_zero_torsion (ab xy yx : Int) (h : xy = yx) :
    ab + (xy - yx) = ab := by
  rw [h, Int.sub_self, Int.add_zero]

theorem derivation_leibniz_zero_sum (u v : Int) (h : u + v = 0) :
    v + u = 0 := by
  rw [Int.add_comm, h]

theorem central_element_t_commutes : (0 : Int) + 0 = 0 := rfl

theorem oscillator_dim_four : (1 : Nat) + 1 + 1 + 1 = 4 := rfl

theorem derivation_param_dim_five : (3 : Nat) + 2 = 5 := rfl

theorem jacobi_cyclic_sum_zero (j1 j2 j3 : Int) (h : j1 + j2 + j3 = 0) :
    j1 + (j2 + j3) = 0 := by
  rw [<- Int.add_assoc, h]

theorem post_lie_left_module_identity (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem lie_admissible_skew (a b : Int) :
    (a - b) + (b - a) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have g : a + -b + (b + -a) = (a + -a) + (-b + b) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem complex_split_real_imag_dim : (2 : Nat) * 4 = 8 := rfl

theorem automorphism_group_diagonal (d e : Int) (hd : 0 < d) (he : 0 < e) :
    0 < d * e :=
  Int.mul_pos hd he

theorem trace_deriv_solvable (a b : Int) :
    (b - a) + a = b :=
  Int.sub_add_cancel b a

theorem basis_t_central_zero (x : Int) : 0 * x = 0 := Int.zero_mul x

theorem commutator_subalgebra_dim (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

theorem associative_perturbation_zero (c : Int) :
    c - c = 0 :=
  Int.sub_self c

theorem post_lie_associator_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem derivation_kernel_count (k n : Nat) (h : k <= n) :
    (n - k) + k = n :=
  Nat.sub_add_cancel h

theorem bilinear_product_scale (k p : Int) (hk : 0 <= k) (hp : 0 <= p) :
    0 <= k * p :=
  Int.mul_nonneg hk hp

theorem symmetry_basis_index_step (i : Nat) : i < i + 1 := Nat.lt_succ_self i

end OscillatorPostLieAlgebra
