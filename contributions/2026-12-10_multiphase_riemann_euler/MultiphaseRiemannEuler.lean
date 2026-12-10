namespace MultiphaseRiemannEuler

theorem total_flux_div_free (f1 f2 f3 : Int) (h1 : f1 = f2) (h2 : f2 = f3) :
    (f2 - f1) + (f3 - f2) = 0 := by
  rw [h1, h2, Int.sub_self]
  rfl

theorem phase_mass_conservation (r1 r2 f12 f21 : Int) :
    (r1 - (f12 - f21)) + (r2 - (f21 - f12)) = r1 + r2 := by
  have hs1 : r1 - (f12 - f21) = r1 + (-f12 + f21) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have hs2 : r2 - (f21 - f12) = r2 + (-f21 + f12) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have hf1 : -(f12) + f12 = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have hf2 : -(f21) + f21 = 0 := by rw [Int.add_comm, ← Int.sub_eq_add_neg, Int.sub_self]
  have heq :
      (r1 + (-f12 + f21)) + (r2 + (-f21 + f12)) =
      (r1 + r2) + ((-f12 + f12) + (-f21 + f21)) := by
    ac_rfl
  rw [hs1, hs2, heq, hf1, hf2, Int.add_zero, Int.add_zero]

theorem kinetic_energy_nonneg (r u : Int) (hr : 0 <= r) :
    0 <= r * (u * u) := by
  have hu : 0 <= u * u := by
    match Int.le_total 0 u with
    | Or.inl h => exact Int.mul_nonneg h h
    | Or.inr h =>
      have hn := Int.neg_nonneg_of_nonpos h
      have hm := Int.mul_nonneg hn hn
      rw [Int.neg_mul_neg] at hm
      exact hm
  exact Int.mul_nonneg hr hu

theorem totally_geodesic_neumann_zero (u : Int) :
    (0 : Int) * u = 0 :=
  Int.zero_mul u

theorem momentum_sum_comm (m1 m2 : Int) :
    m1 + m2 = m2 + m1 :=
  Int.add_comm m1 m2

theorem pressure_gradient_orthogonal (p1 p2 : Int) (h : p1 + p2 = 0) :
    p1 + p2 + 0 = 0 := by
  rw [Int.add_zero]
  exact h

theorem positive_density_phase (r : Int) (hr : 0 < r) :
    0 < r + 1 :=
  Int.lt_trans hr (Int.lt_succ r)

theorem boundary_impermeable_normal (un : Int) (h : un = 0) :
    un * un = 0 := by
  rw [h, Int.mul_zero]

theorem phase_count_positive (n : Nat) :
    0 < n + 1 :=
  Nat.succ_pos n

theorem density_sum_monotone (r1 r2 d : Int) (h : r1 <= r2) :
    r1 + d <= r2 + d :=
  Int.add_le_add_right h d

theorem curvature_radius_pos (r : Int) (h : 0 < r) :
    0 < 2 * r :=
  Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) h

theorem hodge_decomposition_pair (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    0 <= a + b :=
  Int.add_nonneg ha hb

theorem vorticity_transport_zero_diff (w : Int) :
    w - w = 0 :=
  Int.sub_self w

theorem manifold_dim_lower (d : Nat) (h : 2 <= d) :
    1 <= d :=
  Nat.le_trans (Nat.le_succ 1) h

theorem continuity_advection_balance (d1 d2 d3 : Int) :
    (d1 + d2) + d3 = d1 + (d2 + d3) :=
  Int.add_assoc d1 d2 d3

theorem two_phase_energy_split (k1 k2 ktot : Int) (hk2 : 0 <= k2) (h : k1 + k2 = ktot) :
    k1 <= ktot := by
  have hle : k1 <= k1 + k2 := Int.le_add_of_nonneg_right hk2
  rw [h] at hle
  exact hle

theorem neumann_second_ff_scale (c u : Int) (hc : 0 <= c) (hu : 0 <= u) :
    -(c * u) <= 0 :=
  Int.neg_nonpos_of_nonneg (Int.mul_nonneg hc hu)

theorem bernoulli_head_shift (p k : Int) :
    (p + k) - k = p :=
  Int.add_sub_cancel p k

theorem periodic_cell_index (n : Nat) :
    n < n + 1 :=
  Nat.lt_succ_self n

theorem zero_gravity_momentum_drop (r : Int) :
    r * 0 = 0 :=
  Int.mul_zero r

end MultiphaseRiemannEuler
