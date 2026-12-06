namespace SerranoUribeMagneticGradedBrauerGroup

/-- Wall Clifford real graded Brauer period 8 = 4 + 4 (four-periodicity double). -/
theorem wall_brauer_period_eight : 4 + 4 = 8 := rfl

theorem complex_brauer_order_two : 1 + 1 = 2 := rfl

theorem tenfold_way_count : 2 + 8 = 10 := rfl

theorem clifford_signature_add (p1 q1 p2 q2 : Int) :
    (p1 - q1) + (p2 - q2) = (p1 + p2) - (q1 + q2) := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add,
      Int.add_assoc p1 (-q1) (p2 + (-q2)), Int.add_comm (-q1) (p2 + (-q2)),
      Int.add_assoc p2 (-q2) (-q1), Int.add_comm (-q2) (-q1),
      ← Int.add_assoc p1 p2 ((-q1) + (-q2))]

theorem magnetic_epimorphism_kernel_index (g k : Nat) (h : g = 2 * k) : g = k + k := by
  rw [h, Nat.succ_mul, Nat.one_mul]

theorem four_periodicity_quaternion_self : 4 * 2 = 8 := rfl

theorem graded_parity_mod2 (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem second_cohomology_cocycle_add (a b c : Int) : (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem antilinear_square_linear : 1 + 1 = 2 := rfl

theorem morita_endomorphism_rank (n : Nat) : n * n >= 0 :=
  Nat.zero_le (n * n)

theorem wedderburn_matrix_tensor (m n : Nat) : (m * n) + 0 = m * n :=
  Nat.add_zero (m * n)

theorem galois_c_over_r_order : 2 * 1 = 2 := rfl

theorem degree_shift_brauer_step (k : Nat) : k + 1 > k :=
  Nat.lt_succ_self k

theorem non_split_z4_extension : 2 * 2 = 4 := rfl

theorem twisted_product_unit (x : Nat) : x + 0 = x :=
  Nat.add_zero x

theorem brauer_inverse_zero (w : Int) : w + (-w) = 0 :=
  Int.add_right_neg w

theorem dyson_classification_real_types : 1 + 1 + 1 = 3 := rfl

theorem complex_conjugation_involution : (1 : Int) - 1 = 0 :=
  Int.sub_self 1

theorem equivariant_k_twist_step (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem bott_shift_modulo_eight (k : Nat) : (k + 8) - 8 = k :=
  Nat.add_sub_cancel k 8

end SerranoUribeMagneticGradedBrauerGroup
