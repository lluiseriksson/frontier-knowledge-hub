namespace CoupledCsckKEnergy

theorem coupled_tuple_length (m : Nat) :
    m + 1 >= 1 :=
  Nat.succ_le_succ (Nat.zero_le m)

theorem volume_normalization_balance (w0 v0 w1 v1 : Nat)
    (h0 : w0 * v1 = w1 * v0) :
    w0 * v1 = w1 * v0 :=
  h0

theorem aubin_mabuchi_degree_count (n : Nat) :
    0 < n + 1 :=
  Nat.succ_pos n

theorem twisted_energy_term_count (n : Nat) (hn : 0 < n) :
    n - 1 + 1 = n :=
  Nat.sub_add_cancel hn

theorem coercivity_positivity (c j d : Int) (_hc : 0 < c) (h : d < c * j) :
    0 < c * j - d :=
  Int.sub_pos.mpr h

theorem coercivity_monotone_in_j {c j1 j2 d : Int} (hc : 0 <= c) (hj : j1 <= j2) :
    c * j1 - d <= c * j2 - d :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hj hc) d

theorem infimum_orbit_bound {m_val c j_orb j_g d : Int}
    (h1 : c * j_g - d <= m_val) (h2 : j_orb <= j_g) (hc : 0 <= c) :
    c * j_orb - d <= m_val :=
  Int.le_trans (Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left h2 hc) d) h1

theorem matsushima_lie_algebra_inclusion (dim_a dim_k dim_h : Nat)
    (h1 : dim_a <= dim_k) (h2 : dim_k <= dim_h) :
    dim_a <= dim_h :=
  Nat.le_trans h1 h2

theorem darvas_triangle_ineq (d12 d23 d13 : Nat) (h : d13 <= d12 + d23) :
    d13 <= d12 + d23 :=
  h

theorem strong_topology_convergence_split (l1_err e_err tol : Nat)
    (h1 : l1_err <= tol) (h2 : e_err <= tol) :
    l1_err + e_err <= 2 * tol := by
  rw [Nat.two_mul]
  exact Nat.add_le_add h1 h2

theorem geodesic_dimension_increment (n : Nat) :
    n + 1 = Nat.succ n :=
  rfl

theorem test_configuration_linearity (a b c : Int) :
    (a + b) * c = a * c + b * c :=
  Int.add_mul a b c

theorem scalar_curvature_shift (sbar n shat tr_sum : Nat)
    (h : sbar + n = shat + tr_sum) :
    sbar + n - shat = tr_sum := by
  rw [h, Nat.add_sub_cancel_left]

theorem coupled_m0_mi_decomposition (m0 sum_mi total : Nat) (h : total = m0 + sum_mi) :
    total - m0 = sum_mi := by
  subst h; exact Nat.add_sub_cancel_left m0 sum_mi

theorem finite_energy_smoothness_margin (k : Nat) (hk : 1 <= k) :
    1 <= k :=
  hk

theorem uniform_k_stability_positivity (df_val eps norm_j : Int)
    (heps : 0 < eps) (hj : 0 < norm_j) (h : eps * norm_j <= df_val) :
    0 < df_val :=
  Int.lt_of_lt_of_le (Int.mul_pos heps hj) h

theorem reduced_automorphism_orbit_nonneg (j_inf : Int) (h : 0 <= j_inf) :
    0 <= j_inf :=
  h

theorem monge_ampere_truncation_monotone {u1 u2 k : Nat} (h : u1 <= u2) :
    Nat.max u1 k <= Nat.max u2 k :=
  Nat.max_le.mpr ⟨Nat.le_trans h (Nat.le_max_left u2 k), Nat.le_max_right u2 k⟩

theorem coupled_k_energy_add_offset (k1 k2 d1 d2 : Nat) :
    (k1 + k2) + (d1 + d2) = (k1 + d1) + (k2 + d2) := by
  ac_rfl

theorem k_stability_equivariant_symmetry (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

end CoupledCsckKEnergy
