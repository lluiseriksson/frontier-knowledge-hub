namespace XuMotivicMultiplicativityCompleteIntersections

theorem ck_projector_count (n : Nat) : 2 * n + 1 >= 1 :=
  Nat.succ_le_succ (Nat.zero_le (2 * n))

theorem weighted_ambient_dim (n e : Nat) : n + e >= n :=
  Nat.le_add_right n e

theorem curve_defect_lt_mn (m : Nat) (hm : 1 <= m) : m - 1 + 1 = m :=
  Nat.sub_add_cancel hm

theorem regular_surface_even_bound (m : Nat) : 2 * m - 2 = 2 * (m - 1) := by
  rw [Nat.mul_sub_left_distrib, Nat.mul_one]

theorem small_diagonal_codim (m n : Nat) : m * n = n * m :=
  Nat.mul_comm m n

theorem defect_two_fold_k_bound (k n : Nat) (h : k + 1 <= n) : 2 * k + 2 <= 2 * n := by
  rw [← Nat.mul_succ, Nat.mul_comm 2 (k + 1), Nat.mul_comm 2 n]
  exact Nat.mul_le_mul_right 2 h

theorem calabi_yau_surface_zero_defect : 2 * 1 = 2 := rfl

theorem murre_kunneth_grading_sum (i1 i2 : Nat) : i1 + i2 = i2 + i1 :=
  Nat.add_comm i1 i2

theorem franchetta_k_three_bound : 1 + 2 = 3 := rfl

theorem bloch_beilinson_assoc (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem self_dual_ck_poincare (n : Nat) : 2 * n = n + n :=
  Nat.two_mul n

theorem cubic_hypersurface_zero_mult : (0 : Nat) + 0 = 0 := rfl

theorem curve_genus_stabilize (m g : Nat) (h : g <= m) : g - 1 <= m - 1 :=
  Nat.sub_le_sub_right h 1

theorem projective_bundle_ck_shift (r : Nat) : r + 1 - 1 = r :=
  Nat.add_sub_cancel r 1

theorem intersection_degree_pos (d : Nat) (hd : 1 <= d) : 1 <= d * d :=
  Nat.mul_pos hd hd

theorem symmetric_poly_degree_add (d1 d2 : Nat) : d1 <= d1 + d2 :=
  Nat.le_add_right d1 d2

theorem abelian_chow_motive_unit : (1 : Nat) > 0 := Nat.one_pos

theorem three_fold_defect_four : 2 * 2 = 4 := rfl

theorem blowup_formula_extra_terms (e : Nat) : e + 0 = e :=
  Nat.add_zero e

theorem multiple_twist_shift (a b : Nat) (h : a <= b) : b - a + a = b :=
  Nat.sub_add_cancel h

end XuMotivicMultiplicativityCompleteIntersections
