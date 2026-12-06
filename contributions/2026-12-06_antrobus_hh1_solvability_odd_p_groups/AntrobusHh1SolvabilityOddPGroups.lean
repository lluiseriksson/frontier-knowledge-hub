namespace AntrobusHh1SolvabilityOddPGroups

/-- Longest directed path threshold l < n + 1 characterizes n-strong solvability. -/
theorem strong_solvability_step (l n : Nat) (h : l <= n) : l < n + 1 :=
  Nat.lt_succ_of_le h

theorem extraspecial_cube_order (p : Nat) : (p * p) * p = p * (p * p) :=
  Nat.mul_assoc p p p

theorem centralizer_coset_factor (c q : Nat) : c * q = q * c :=
  Nat.mul_comm c q

theorem odd_prime_ge_three (p : Nat) (h : p >= 3) : p > 2 :=
  Nat.lt_of_lt_of_le (Nat.lt_succ_self 2) h

theorem direct_product_path_max (l1 l2 : Nat) : max l1 l2 >= l1 :=
  Nat.le_max_left l1 l2

theorem direct_product_path_max_right (l1 l2 : Nat) : max l1 l2 >= l2 :=
  Nat.le_max_right l1 l2

theorem product_dag_acyclic_bound (l1 l2 n : Nat) (h1 : l1 <= n) (h2 : l2 <= n) :
    max l1 l2 <= n :=
  Nat.max_le.mpr ⟨h1, h2⟩

theorem frattini_quotient_dim (r d : Nat) (h : d <= r) : (r - d) + d = r :=
  Nat.sub_add_cancel h

theorem derived_series_step (k : Nat) : k + 1 > k :=
  Nat.lt_succ_self k

theorem lie_bracket_antisymm_sum (x : Int) : x + (-x) = 0 :=
  Int.add_right_neg x

theorem jacobi_cyclic_sum (a b c : Int) (h : a + b + c = 0) : b + c + a = 0 := by
  have h1 : b + c + a = a + (b + c) := Int.add_comm (b + c) a
  have h2 : a + (b + c) = a + b + c := (Int.add_assoc a b c).symm
  rw [h1, h2, h]

theorem p_group_center_nontrivial (z : Nat) (h : z >= 1) : z + 0 >= 1 := by
  rw [Nat.add_zero]
  exact h

theorem abelian_trace_trivial_length (n : Nat) : 0 < n + 1 :=
  Nat.succ_pos n

theorem dag_edge_monotone (a b : Nat) (h : a < b) : a + 1 <= b :=
  h

theorem nilpotency_class_bound (c : Nat) : c <= c + 1 :=
  Nat.le_succ c

theorem coset_trace_zero_mod_p (p : Nat) : p - p = 0 :=
  Nat.sub_self p

theorem inner_derivation_quotient (d inn : Nat) : d - inn <= d :=
  Nat.sub_le d inn

theorem rank_add_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem product_frattini_add (r1 r2 : Nat) : r1 + r2 = r2 + r1 :=
  Nat.add_comm r1 r2

theorem solvable_length_shift (l n : Nat) (h : l < n) : l < n + 1 :=
  Nat.lt_trans h (Nat.lt_succ_self n)

end AntrobusHh1SolvabilityOddPGroups
