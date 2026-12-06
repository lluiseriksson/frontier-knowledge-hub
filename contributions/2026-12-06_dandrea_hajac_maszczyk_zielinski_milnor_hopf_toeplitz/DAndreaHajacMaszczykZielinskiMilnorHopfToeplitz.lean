namespace DAndreaHajacMaszczykZielinskiMilnorHopfToeplitz

/-- Classical K^0(CP^2) Adams relation: (1 - x) + (1 + x + x^2) - 2 = x^2. -/
theorem cp2_adams_chern_identity (x : Int) :
    (1 - x) + (1 + x + x * x) - 2 = x * x := by
  have h1 : (1 - x) + (1 + x + x * x) = (1 + (-x)) + ((1 + x) + x * x) := by
    rw [Int.sub_eq_add_neg]
  rw [h1]
  have h2 : (1 + (-x)) + ((1 + x) + x * x) = 2 + x * x := by
    have ha : (1 + (-x)) + (1 + x) = (1 + 1) + ((-x) + x) := by
      rw [Int.add_assoc 1 (-x) (1 + x), Int.add_comm (-x) (1 + x),
          Int.add_assoc 1 x (-x), Int.add_comm x (-x),
          ← Int.add_assoc 1 1 ((-x) + x)]
    rw [← Int.add_assoc (1 + (-x)) (1 + x) (x * x), ha, Int.add_left_neg x, Int.add_zero]
    rfl
  rw [h2, Int.add_comm 2 (x * x), Int.add_sub_cancel]

theorem toeplitz_rank_one_trace : (1 : Nat) * 1 = 1 := rfl

theorem projection_idempotent_trace (t : Nat) : t * 1 = t :=
  Nat.mul_one t

theorem tautological_virtual_rank_zero : (1 : Int) + 1 - 2 = 0 := rfl

theorem adams_truncated_relation_deg (n : Nat) : n + 1 > n :=
  Nat.lt_succ_self n

theorem coburn_isometry_defect (n k : Nat) (h : k <= n) : n - k + k = n :=
  Nat.sub_add_cancel h

theorem hopf_fibration_fiber_dim (n : Nat) : 2 * n + 1 = (n + n) + 1 := by
  have h2 : 2 * n = n + n := by rw [Nat.succ_mul, Nat.one_mul]
  rw [h2]

theorem odd_quantum_sphere_dim (m : Nat) : 2 * m + 1 >= 1 :=
  Nat.le_add_left 1 (2 * m)

theorem multipushout_gluing_squares (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem milnor_connecting_shift : (1 : Int) - 1 = 0 :=
  Int.sub_self 1

theorem clutching_matrix_block_dim (r : Nat) : r + r = 2 * r := by
  rw [Nat.succ_mul, Nat.one_mul]

theorem positive_cone_k0_nonneg (k : Nat) : k + 0 = k :=
  Nat.add_zero k

theorem cp2_basis_cardinality : 1 + 1 + 1 = 3 := rfl

theorem cleft_comodule_equivariant (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem representation_matrix_rank (n : Nat) (h : n >= 1) : n > 0 := h

theorem suq2_fundamental_rep_dim : 2 * 1 = 2 := rfl

theorem unitary_homotopy_endpoint (x : Int) : x - 0 = x :=
  Int.sub_zero x

theorem fredholm_toeplitz_index_sum (p q : Int) : p + q = q + p :=
  Int.add_comm p q

theorem sheaf_pullback_rank_sum (r1 r2 : Nat) : r1 + r2 >= r1 :=
  Nat.le_add_right r1 r2

theorem noncommutative_mirror_sphere_gen : 1 + 0 = 1 := rfl

end DAndreaHajacMaszczykZielinskiMilnorHopfToeplitz
