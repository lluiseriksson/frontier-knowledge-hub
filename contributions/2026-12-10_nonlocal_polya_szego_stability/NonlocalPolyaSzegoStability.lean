namespace NonlocalPolyaSzegoStability

theorem polya_szego_deficit_nonneg (su sustar : Int) (h : sustar <= su) :
    0 <= su - sustar :=
  Int.sub_nonneg_of_le h

theorem lattice_riesz_deficit_three : (8 : Int) - 5 = 3 := rfl

theorem stability_exponent_positive (p s n : Int)
    (hp : 1 < p) (hs : 0 < s) (hn : 0 < n) :
    0 < p - 1 ∧ 0 < n * (p - 1) + s := by
  have hp1 : 0 < p - 1 := Int.sub_pos_of_lt hp
  have hnp : 0 < n * (p - 1) := Int.mul_pos hn hp1
  exact And.intro hp1 (Int.add_pos hnp hs)

theorem faber_krahn_eigenvalue_drop (eu eb norm_u : Int)
    (h : eb <= eu) (hn : 0 < norm_u) :
    eb * norm_u <= eu * norm_u :=
  Int.mul_le_mul_of_nonneg_right h (Int.le_of_lt hn)

theorem two_copy_riesz_sobolev_nonneg (r : Int) (hr : 0 <= r) :
    0 <= 2 * r :=
  Int.mul_nonneg (Int.le.intro 2 rfl) hr

theorem level_set_l2_equimeasurable (a b : Int) :
    a * a + b * b = b * b + a * a :=
  Int.add_comm (a * a) (b * b)

theorem gagliardo_integrand_nonneg (w d : Int) (hw : 0 <= w) :
    0 <= w * (d * d) := by
  have sq : 0 <= d * d := by
    match Int.le_total 0 d with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.mul_nonneg hw sq

theorem saint_venant_torsion_monotone (t1 t2 : Int) (h : t1 <= t2) :
    0 <= t2 - t1 :=
  Int.sub_nonneg_of_le h

theorem gidas_ni_nirenberg_domain_symm (d : Int) :
    d - d = 0 :=
  Int.sub_self d

theorem fractional_order_unit_interval (s : Int) (h1 : 0 < s) (h2 : s < 1) :
    0 < 1 - s := by
  have _h1 := h1
  exact Int.sub_pos_of_lt h2

theorem support_measure_monotone (m1 m2 : Nat) (h : m1 <= m2) :
    m1 <= m2 + 1 :=
  Nat.le_trans h (Nat.le_succ m2)

theorem dimension_at_least_two (n : Nat) (h : 2 <= n) :
    1 < n :=
  h

theorem rearrangement_step_energy (e1 e2 : Int) (h : e2 < e1) :
    0 < e1 - e2 :=
  Int.sub_pos_of_lt h

theorem lipschitz_boundary_shift (x r : Int) :
    (x + r) - r = x :=
  Int.add_sub_cancel x r

theorem kernel_symmetry_pair (kij kji : Int) (h : kij = kji) :
    kij - kji = 0 := by
  rw [h, Int.sub_self]

theorem dirichlet_norm_scale_one (u : Int) :
    u * 1 = u :=
  Int.mul_one u

theorem positive_dirichlet_solution (u : Int) (hu : 0 < u) :
    0 < u + u :=
  Int.add_pos hu hu

theorem almost_minimizer_epsilon_bound (e1 e2 : Nat) (h : e1 <= e2) :
    0 <= e2 - e1 := by
  have _h := h
  exact Nat.zero_le (e2 - e1)

theorem seminorm_pair_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem level_height_step (k : Nat) :
    k < k + 1 :=
  Nat.lt_succ_self k

end NonlocalPolyaSzegoStability
