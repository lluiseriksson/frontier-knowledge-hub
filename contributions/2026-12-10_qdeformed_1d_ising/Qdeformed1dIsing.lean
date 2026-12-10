namespace Qdeformed1dIsing

theorem q_add_homomorphism (x y r : Int) :
    1 + r * (x + y + r * x * y) = (1 + r * x) * (1 + r * y) := by
  simp only [Int.add_mul, Int.mul_add, Int.one_mul, Int.mul_one]
  have g2 : (r * x) * (r * y) = r * (r * x * y) := by ac_rfl
  rw [g2]
  ac_rfl

theorem q_add_commutative (x y q : Int) :
    x + y + (1 - q) * x * y = y + x + (1 - q) * y * x := by
  have c1 : x + y = y + x := Int.add_comm x y
  have c2 : (1 - q) * x * y = (1 - q) * y * x := by ac_rfl
  rw [c1, c2]

theorem q_add_associative (x y z r : Int) :
    (x + y + r * x * y) + z + r * (x + y + r * x * y) * z =
    x + (y + z + r * y * z) + r * x * (y + z + r * y * z) := by
  simp only [Int.add_mul, Int.mul_add]
  ac_rfl

theorem q_add_zero_right (x q : Int) :
    x + 0 + (1 - q) * x * 0 = x := by
  rw [Int.add_zero, Int.mul_zero, Int.add_zero]

theorem boltzmann_gibbs_limit_q1 (x y : Int) :
    x + y + (1 - 1) * x * y = x + y := by
  rw [Int.sub_self, Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem symmetric_spin_pair_split (s1 s2 : Int) :
    s1 + s2 = s2 + s1 :=
  Int.add_comm s1 s2

theorem transfer_matrix_det_pos (a b : Int) (h : b * b < a * a) :
    0 < a * a - b * b :=
  Int.sub_pos_of_lt h

theorem perron_frobenius_gap (lp lm : Int) (h : lm < lp) :
    0 < lp - lm :=
  Int.sub_pos_of_lt h

theorem ising_chain_sites_pos (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

theorem inverse_temp_beta_nonneg (b : Int) (hb : 0 <= b) :
    0 <= 2 * b :=
  Int.mul_nonneg (Int.le.intro 2 rfl) hb

theorem partition_function_weight_pos (z : Int) (hz : 0 < z) :
    0 < z * z :=
  Int.mul_pos hz hz

theorem periodic_boundary_mod (s1 sn : Int) (h : s1 = sn) :
    s1 - sn = 0 := by
  rw [h, Int.sub_self]

theorem ground_state_aligned_energy : (-1 : Int) * (-1) = 1 := rfl

theorem local_pair_sum_assoc (e1 e2 e3 : Int) :
    (e1 + e2) + e3 = e1 + (e2 + e3) :=
  Int.add_assoc e1 e2 e3

theorem magnetic_field_symmetry (h : Int) :
    h + (-h) = 0 :=
  Int.add_right_neg h

theorem thermodynamic_limit_step (n : Nat) : n < n + 1 := Nat.lt_succ_self n

theorem coupling_j_positive (j : Int) (hj : 0 < j) :
    0 <= j :=
  Int.le_of_lt hj

theorem tsallis_entropy_index_step (q1 q2 : Int) (h : q1 <= q2) :
    0 <= q2 - q1 :=
  Int.sub_nonneg_of_le h

theorem spin_flip_involution : (-1 : Int) * 1 = -1 := rfl

theorem two_by_two_transfer_dim : (1 : Nat) + 1 = 2 := rfl

end Qdeformed1dIsing
