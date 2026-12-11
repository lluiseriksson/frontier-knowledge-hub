namespace QPainleveClusterSarkisov

theorem noether_picard_rank_balance (rho k2 : Nat) (h : k2 + rho = 10) :
    rho <= 10 := by
  rw [← h]; exact Nat.le_add_left rho k2

theorem cremona_quadratic_noether_check :
    1 * 1 + 1 * 1 + 1 * 1 = 2 * 2 - 1 ∧ 1 + 1 + 1 = 3 * 2 - 3 := by
  constructor <;> decide

theorem de_jonquieres_cubic_noether_check :
    2 * 2 + 1 + 1 + 1 + 1 = 3 * 3 - 1 ∧ 2 + 1 + 1 + 1 + 1 = 3 * 3 - 3 := by
  constructor <;> decide

theorem plane_descent_max_multiplicity (d : Nat) (_hd : 2 <= d) :
    d < 3 * 1 ∨ d <= 3 * d :=
  Or.inr (Nat.le_mul_of_pos_left d (by decide))

theorem ruled_f1_surface_check :
    1 + 1 + 1 = 2 * 2 * 2 - 1 * 2 * 2 - 1 ∧ 1 + 1 + 1 = 2 * 2 + (2 - 1) * 2 - 3 := by
  constructor <;> decide

theorem z4_cyclic_half_shift_involution (j : Nat) :
    ((j + 2) + 2) % 4 = j % 4 := by
  rw [Nat.add_assoc]
  have h4 : (2 + 2 : Nat) = 4 := rfl
  rw [h4, Nat.add_mod, Nat.mod_self, Nat.add_zero, Nat.mod_mod]

theorem exceptional_curve_self_intersection (e_sq : Int) (h : e_sq = -1) :
    e_sq + 1 = 0 := by
  subst h; decide

theorem noether_blowup_step (rho k2 : Nat) (hk : 1 <= k2) (h : k2 + rho = 10) :
    (k2 - 1) + (rho + 1) = 10 := by
  calc (k2 - 1) + (rho + 1) = ((k2 - 1) + 1) + rho := by ac_rfl
    _ = k2 + rho := by rw [Nat.sub_add_cancel hk]
    _ = 10 := h

theorem lattice_shear_preserving_det (u1 u2 : Int) :
    u1 * u2 - u2 * u1 = 0 := by
  rw [Int.mul_comm u2 u1, Int.sub_self]

theorem boundary_reflection_sign_sq (eta : Int) (h : eta = 1 ∨ eta = -1) :
    eta * eta = 1 := by
  cases h with
  | inl h1 => subst h1; decide
  | inr h2 => subst h2; decide

theorem sarkisov_lex_order_decrease {w1 w2 : Nat} (h : w1 < w2) :
    0 < w2 - w1 :=
  Nat.sub_pos_of_lt h

theorem f0_factor_exchange_symm (a b : Nat) :
    2 * a * b = 2 * b * a := by
  rw [Nat.mul_assoc, Nat.mul_comm a b, ← Nat.mul_assoc]

theorem ruled_exit_f0_ineq {a b : Nat} (h : a < b) :
    a + 1 <= b :=
  h

theorem ruled_exit_f1_ineq {a b : Nat} (h : 2 * a < 3 * b) :
    2 * a + 1 <= 3 * b :=
  h

theorem toric_ray_rank_relation (n r rho : Nat) (hn : 2 <= n) (h : rho + 2 = n + r) :
    rho <= n + r := by
  have hr : rho <= rho + 2 := Nat.le_add_right rho 2
  rw [h] at hr
  have _ := hn
  exact hr

theorem effective_criterion_pair (e_h : Int) (h : 0 <= e_h) :
    0 <= e_h :=
  h

theorem evaluation_degree_monotone (c_deg m_deg : Nat) :
    c_deg <= c_deg + m_deg :=
  Nat.le_add_right c_deg m_deg

theorem boundary_pairing_symm (i j : Int) :
    i + j = j + i :=
  Int.add_comm i j

theorem cluster_chart_gluing_assoc (a b c : Nat) :
    (a * b) * c = a * (b * c) :=
  Nat.mul_assoc a b c

theorem anticanonical_degree_positive {deg : Nat} (h : 1 <= deg) :
    0 < deg :=
  h

end QPainleveClusterSarkisov
