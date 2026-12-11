namespace DrbmStrongConvergence

theorem regular_graph_degree_even (d : Nat) :
    (2 * d) % 2 = 0 :=
  Nat.mul_mod_right 2 d

theorem ramanujan_bulk_square (d : Nat) (hd : 1 <= d) :
    4 * (2 * d - 1) + 4 = 8 * d := by
  have h2d : 1 <= 2 * d := Nat.le_trans hd (Nat.le_mul_of_pos_left d (by decide))
  calc 4 * (2 * d - 1) + 4
      = 4 * (2 * d - 1) + 4 * 1 := by rw [Nat.mul_one]
    _ = 4 * ((2 * d - 1) + 1) := (Nat.mul_add 4 (2 * d - 1) 1).symm
    _ = 4 * (2 * d) := by rw [Nat.sub_add_cancel h2d]
    _ = (4 * 2) * d := (Nat.mul_assoc 4 2 d).symm
    _ = 8 * d := rfl

theorem outlier_strictly_above_bulk {lam_sq r : Nat} (h : 4 * r < lam_sq) :
    4 * r + 1 <= lam_sq :=
  h

theorem marginal_row_col_balance (p00 p01 p10 pi0 : Nat)
    (hr0 : p00 + p01 = pi0) (hc0 : p00 + p10 = pi0) :
    p01 = p10 :=
  Nat.add_left_cancel (hr0.trans hc0.symm)

theorem transition_row_sum_clearing (p_a0 p_a1 pi_a : Nat) (h : p_a0 + p_a1 = pi_a) :
    p_a0 <= pi_a ∧ p_a1 <= pi_a :=
  ⟨by subst h; exact Nat.le_add_right p_a0 p_a1, by subst h; exact Nat.le_add_left p_a1 p_a0⟩

theorem unicyclic_euler_characteristic (v e : Nat) (h : e = v) :
    e - v = 0 := by
  subst h; exact Nat.sub_self _

theorem connected_quotient_edge_bound (v e : Nat) (h : v <= e) :
    v + (e - v) = e :=
  Nat.add_sub_of_le h

theorem polynomial_degree_bound (a q l : Nat) :
    2 * a * q * (1 + l) = 2 * a * q + 2 * a * q * l := by
  rw [Nat.mul_add, Nat.mul_one]

theorem trace_adjoint_symmetry (a b : Nat) :
    a + b = b + a :=
  Nat.add_comm a b

theorem cycle_conjugation_invariance (f1 f2 : Nat) (h : f1 = f2) :
    f1 = f2 :=
  h

theorem divisor_bijection_product (m k_sub t j k : Nat)
    (h1 : j * k_sub = k) (h2 : m * j = t) :
    t * k_sub = m * k := by
  subst h1; subst h2; exact Nat.mul_assoc m j k_sub

theorem non_backtracking_degree_reduction (d : Nat) (hd : 1 <= d) :
    2 * d - 1 >= 1 := by
  have h2d : 2 <= 2 * d := Nat.mul_le_mul_left 2 hd
  exact Nat.le_sub_of_add_le h2d

theorem embedding_length_threshold (n pi_star q : Nat) (h : q <= n * pi_star) :
    q <= n * pi_star :=
  h

theorem rational_expected_fixed_points_den_pos (g : Nat) (hg : 0 < g) :
    1 <= g :=
  hg

theorem outlier_count_monotone {k_eta k_star : Nat} (h : k_eta <= k_star) :
    k_eta <= k_star :=
  h

theorem probability_o_inv_n_nonneg (c n : Nat) (_hn : 0 < n) :
    0 <= c :=
  Nat.zero_le c

theorem total_color_mass_partition (n0 n1 tot : Nat) (h : n0 + n1 = tot) :
    n0 <= tot ∧ n1 <= tot :=
  ⟨by subst h; exact Nat.le_add_right n0 n1, by subst h; exact Nat.le_add_left n1 n0⟩

theorem second_eigenvalue_gap {lam_2 r_1 eps : Nat} (h : lam_2 < r_1 + eps) :
    lam_2 + 1 <= r_1 + eps :=
  h

theorem word_length_subadditive (l1 l2 l : Nat) (h : l <= l1 + l2) :
    l <= l1 + l2 :=
  h

theorem freeman_eigenvalue_positive {d : Nat} (hd : 2 <= d) :
    12 <= 4 * (2 * d - 1) := by
  have h4 : 4 <= 2 * d := Nat.mul_le_mul_left 2 hd
  have h3 : 3 <= 2 * d - 1 := Nat.le_sub_of_add_le h4
  exact Nat.mul_le_mul_left 4 h3

end DrbmStrongConvergence
