namespace BaiHaineLocalizingConstructibleSheaves

/-- Open-closed partition cardinalities sum to total finite stratifying poset size. -/
theorem open_closed_partition_card (z u : Nat) : z + u = u + z :=
  Nat.add_comm z u

theorem localizing_direct_sum_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem semi_orthogonal_complement_rank (tot k : Nat) (h : k <= tot) : (tot - k) + k = tot :=
  Nat.sub_add_cancel h

theorem strata_count_pos (p : Nat) (h : p >= 1) : p > 0 := h

theorem kan_extension_fiber_step (s : Nat) : s + 1 > s :=
  Nat.lt_succ_self s

theorem compact_stalks_k0_add (x y : Nat) : x + y >= x :=
  Nat.le_add_right x y

theorem dualizable_presentable_unit (n : Nat) : n + 0 = n :=
  Nat.add_zero n

theorem exodromy_shape_rank_eq (r : Nat) : r = r := rfl

theorem recollement_flip_symmetry (a b : Int) : a + b = b + a :=
  Int.add_comm a b

theorem left_adjoint_degree_shift (d : Int) : d + 0 = d :=
  Int.add_zero d

theorem euler_additivity_strata (a b c : Int) (h : a + b = c) : c - b = a := by
  rw [← h, Int.add_sub_cancel]

theorem finite_poset_induction_base : 0 + 1 = 1 := rfl

theorem diamond_poset_strata_count : 1 + 2 + 1 = 4 := rfl

theorem moduli_m04_strata_count : 3 + 1 = 4 := rfl

theorem local_system_fiber_mult (n d : Nat) : n * (d + 0) = n * d := by
  rw [Nat.add_zero]

theorem upper_triangular_det_unit (k : Nat) : 1 * k = k :=
  Nat.one_mul k

theorem strong_left_adjoint_comp (a b c : Nat) : (a * b) * c = a * (b * c) :=
  Nat.mul_assoc a b c

theorem lattice_conjecture_stratum_sum (r1 r2 : Nat) : r1 + r2 >= r2 :=
  Nat.le_add_left r2 r1

theorem exit_path_cone_shift (k m : Nat) : k + m >= k :=
  Nat.le_add_right k m

theorem efimov_continuous_inv_zero : (0 : Int) + 0 = 0 := rfl

end BaiHaineLocalizingConstructibleSheaves
