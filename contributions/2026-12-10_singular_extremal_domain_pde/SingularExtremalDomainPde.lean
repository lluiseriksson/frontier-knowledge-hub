namespace SingularExtremalDomainPde

theorem hardy_dimension_shift (n : Nat) (h : 10 <= n) :
    8 <= n - 2 := by
  have hn : n = (n - 10) + 10 := (Nat.sub_add_cancel h).symm
  rw [hn]
  exact Nat.add_le_add_right (Nat.zero_le (n - 10)) 8

theorem critical_dim_constants :
    8 * 8 / 4 = 16 := rfl

theorem singular_blowup_coeff (n : Nat) (h : 10 <= n) :
    16 <= 2 * (n - 2) := by
  have hm : 8 <= n - 2 := hardy_dimension_shift n h
  exact Nat.mul_le_mul_left 2 hm

theorem beta_quad_pos (b m : Int) (hb : 0 <= b) (hm : 0 <= m) :
    0 <= b * b + m * b :=
  Int.add_nonneg (Int.mul_nonneg hb hb) (Int.mul_nonneg hm hb)

theorem ellipsoid_radius_monotone (a x : Int) (ha : 0 <= a) (hx : 0 <= x) :
    0 <= a * x :=
  Int.mul_nonneg ha hx

theorem quadratic_stability_nonneg (g p : Int) (h : p <= g) :
    0 <= g - p :=
  Int.sub_nonneg_of_le h

theorem convexity_monotone_f (f1 f2 : Int) (h : f1 <= f2) :
    0 <= f2 - f1 :=
  Int.sub_nonneg_of_le h

theorem extremal_branch_agree (s cap : Int) (h : s <= cap) :
    s <= cap + 0 := by
  rw [Int.add_zero]
  exact h

theorem torsion_max_nonneg (t0 t1 : Int) (h : t1 <= t0) :
    0 <= t0 - t1 :=
  Int.sub_nonneg_of_le h

theorem eigenvalue_first_pos (l1 : Int) (h : 0 < l1) :
    0 < l1 + 1 :=
  Int.lt_trans h (Int.lt_succ l1)

theorem dirichlet_boundary_zero (u : Int) (h : u = 0) :
    u * u = 0 := by
  rw [h, Int.mul_zero]

theorem hardy_denominator_four : (2 : Int) * 2 = 4 := rfl

theorem asymptotic_remainder_pos (r : Int) (h : 0 < r) :
    0 < r + r :=
  Int.add_pos h h

theorem source_ordering (f1 f2 d : Int) (h : f1 <= f2) :
    f1 + d <= f2 + d :=
  Int.add_le_add_right h d

theorem domain_dimension_lower (n : Nat) (h : 10 <= n) :
    3 <= n :=
  Nat.le_trans (Nat.succ_le_succ (Nat.succ_le_succ (Nat.succ_le_succ (Nat.zero_le 7)))) h

theorem gradient_square_sum_nonneg (g1 g2 : Int) (h1 : 0 <= g1) (h2 : 0 <= g2) :
    0 <= g1 + g2 :=
  Int.add_nonneg h1 h2

theorem regular_source_shift (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem singularity_singleton_card : (1 : Nat) + 0 = 1 := rfl

theorem critical_param_lambda_one : (1 : Int) * 1 = 1 := rfl

theorem stability_diff_self (q : Int) :
    q - q = 0 :=
  Int.sub_self q

end SingularExtremalDomainPde
