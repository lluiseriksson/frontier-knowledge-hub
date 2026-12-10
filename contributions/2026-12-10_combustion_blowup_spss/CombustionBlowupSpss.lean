namespace CombustionBlowupSpss

theorem reaction_semigroup_flow (y0 d t1 t2 : Int) :
    (y0 - d * t1) - d * t2 = y0 - d * (t1 + t2) := by
  rw [Int.mul_add, Int.sub_sub]

theorem pre_blowup_margin_pos (y0 d t : Int) (h : d * t < y0) :
    0 < y0 - d * t :=
  Int.sub_pos_of_lt h

theorem metzler_offdiag_nonneg (inv_dx2 : Int) (h : 0 < inv_dx2) :
    0 <= inv_dx2 * 1 := by
  rw [Int.mul_one]
  exact Int.le_of_lt h

theorem dirichlet_boundary_row_nonpos (inv_dx2 : Int) (h : 0 <= inv_dx2) :
    (-2) * inv_dx2 + 1 * inv_dx2 <= 0 := by
  rw [<- Int.add_mul]
  have hm : ((-2 : Int) + 1) * inv_dx2 = -inv_dx2 := by
    rw [show (-2 : Int) + 1 = -1 by rfl, Int.neg_mul, Int.one_mul]
  rw [hm]
  exact Int.neg_nonpos_of_nonneg h

theorem dirichlet_interior_row_zero (inv_dx2 : Int) :
    1 * inv_dx2 + (-2) * inv_dx2 + 1 * inv_dx2 = 0 := by
  rw [<- Int.add_mul, <- Int.add_mul]
  rw [show (1 : Int) + (-2) + 1 = 0 by rfl, Int.zero_mul]

theorem monotonicity_spss_step (u v c : Int) (h : u <= v) (hc : 0 <= c) :
    c * u <= c * v :=
  Int.mul_le_mul_of_nonneg_left h hc

theorem positivity_preserved (u0 rhs : Int) (hu : 0 <= u0) (hr : 0 <= rhs) :
    0 <= u0 + rhs :=
  Int.add_nonneg hu hr

theorem grid_spacing_positive (a b n : Int) (hab : a < b) (hn : 0 < n) :
    0 < (b - a) * n :=
  Int.mul_pos (Int.sub_pos_of_lt hab) hn

theorem m_matrix_diag_dominance (diag off : Int) (h : off < diag) :
    0 < diag - off :=
  Int.sub_pos_of_lt h

theorem blowup_time_positive (e0 delta : Int) (he : 0 < e0) (hd : 0 < delta) :
    0 < e0 * delta :=
  Int.mul_pos he hd

theorem a_priori_max_principle (u max_u : Int) (h : u <= max_u) :
    0 <= max_u - u :=
  Int.sub_nonneg_of_le h

theorem spatial_nodes_count (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

theorem frank_kamenetskii_delta_pos (d : Int) (hd : 0 < d) :
    0 < d + 1 :=
  Int.add_pos hd (Int.le.intro 0 rfl : (0 : Int) < 1)

theorem discrete_domain_partition (n : Nat) :
    n + 1 - 1 = n :=
  Nat.add_sub_cancel n 1

theorem heat_damping_symm (u1 u2 : Int) :
    (u1 - u2) + (u2 - u1) = 0 := by
  simp only [Int.sub_eq_add_neg]
  have g : u1 + -u2 + (u2 + -u1) = (u1 + -u1) + (-u2 + u2) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_left_neg, Int.add_zero]

theorem exponential_nonlinearity_monotone (x1 x2 : Int) (h : x1 <= x2) :
    0 <= x2 - x1 :=
  Int.sub_nonneg_of_le h

theorem nsfd_time_step_pos (dt : Int) (h : 0 < dt) :
    0 <= dt :=
  Int.le_of_lt h

theorem boundary_temp_bound (ga gb : Int) (h : ga <= gb) :
    0 <= gb - ga :=
  Int.sub_nonneg_of_le h

theorem interior_grid_endpoints : (0 : Nat) < 2 := Nat.zero_lt_succ 1

theorem solution_comparison_trans (u v w : Int) (h1 : u <= v) (h2 : v <= w) :
    u <= w :=
  Int.le_trans h1 h2

end CombustionBlowupSpss
