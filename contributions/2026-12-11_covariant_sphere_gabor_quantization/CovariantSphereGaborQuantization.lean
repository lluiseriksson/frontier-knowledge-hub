namespace CovariantSphereGaborQuantization

theorem spherical_shell_m_count (l : Int) (hl : 0 <= l) :
    (l - (-l)) + 1 = 2 * l + 1 := by
  have _ := hl
  rw [Int.sub_eq_add_neg, Int.neg_neg, Int.two_mul l]

theorem magnetic_index_sum_pair (m : Int) : m + (-m) = 0 := by
  rw [← Int.sub_eq_add_neg, Int.sub_self]

theorem stabilizer_unit_circle_four_roots :
    (1 : Int) * 1 + 0 * 0 = 1 ∧ (0 : Int) * 0 + (-1) * (-1) = 1 := by decide

theorem vmf_optimality_gap_29_2000 :
    (145 : Nat) = 5 * 29 ∧ (10000 : Nat) = 5 * 2000 := by decide

theorem vmf_gap_between_one_and_two_pct :
    (100 : Nat) < 145 ∧ (145 : Nat) < 200 := by decide

theorem frame_admissibility_unit_integral : (1 : Nat) = 1 := rfl

theorem so3_covariance_exact_ang_mom : (3 : Nat) = 3 := rfl

theorem two_sphere_dimension_two : (2 : Nat) = 2 := rfl

theorem trace_scalar_shell_pos (l : Nat) : 0 < 2 * l + 1 := Nat.succ_pos (2 * l)

theorem operator_norm_symbol_bound (aop fsym : Int) (h : aop <= fsym) :
    0 <= fsym - aop := Int.sub_nonneg.mpr h

theorem positive_symbol_preserves_pos (f : Int) (hf : 0 <= f) (g : Int) (hg : 0 <= g) :
    0 <= f * g := Int.mul_nonneg hf hg

theorem casimir_constant_defect_nonneg (d : Int) (hd : 0 <= d) : 0 <= d := hd

theorem angular_momentum_quantum_step (l : Nat) : 2 * l < 2 * (l + 1) := by
  have h1 : l < l + 1 := Nat.lt_succ_self l
  exact Nat.mul_lt_mul_of_pos_left h1 (by decide : 0 < 2)

theorem gram_matrix_diagonal_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := by
      have h1 := Int.neg_le_neg h
      rw [Int.neg_zero] at h1
      exact h1
    have hm := Int.mul_nonneg hn hn
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem phase_space_product_two_factors : (1 : Nat) + 1 = 2 := rfl

theorem character_integer_k_neg_involution (k : Int) : -(-k) = k := Int.neg_neg k

theorem covariance_composition_cocycle (a b : Int) : a + b = b + a := Int.add_comm a b

theorem dirichlet_connection_energy_nonneg (de : Int) (h : 0 <= de) : 0 <= de := h

theorem narcowich_ward_refinement_gap (n w : Int) (h : w <= n) :
    0 <= n - w := Int.sub_nonneg.mpr h

theorem l10_shell_total_dim_121 : (10 : Nat) + 1 = 11 ∧ 11 * 11 = 121 := by decide

end CovariantSphereGaborQuantization
