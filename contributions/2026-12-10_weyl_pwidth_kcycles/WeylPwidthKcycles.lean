namespace WeylPwidthKcycles

theorem weyl_exponent_complement (k n : Nat) (h : k <= n) :
    (n - k) + k = n :=
  Nat.sub_add_cancel h

theorem cycle_codimension_pos (k n : Nat) (h : k < n) :
    0 < n - k :=
  Nat.sub_pos_of_lt h

theorem cubical_embedding_dim_strict (d : Nat) :
    d < 2 * d + 1 := by
  have h1 : d <= d + d := Nat.le_add_right d d
  rw [<- Nat.two_mul] at h1
  exact Nat.lt_succ_of_le h1

theorem volume_scale_factor_ge_one (a : Int) (ha : 0 <= a) :
    1 <= 1 + a :=
  Int.le_add_of_nonneg_right ha

theorem weyl_width_monotone (p : Nat) : p < p + 1 := Nat.lt_succ_self p

theorem manifold_dim_two_or_more (n : Nat) (hn : 2 <= n) :
    0 < n :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 1) hn

theorem cycle_k_lower_bound (k : Nat) (hk : 1 <= k) :
    0 < k :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hk

theorem volume_lower_upper_gap (lo hi : Int) (h : lo <= hi) :
    0 <= hi - lo :=
  Int.sub_nonneg_of_le h

theorem simplex_disjoint_union_vol (v1 v2 : Int) (h1 : 0 <= v1) (h2 : 0 <= v2) :
    0 <= v1 + v2 :=
  Int.add_nonneg h1 h2

theorem non_concentration_slack (m h : Int) (hm : 0 <= m) (hh : 0 <= h) :
    0 <= m + h :=
  Int.add_nonneg hm hh

theorem mass_continuity_diff (m1 m2 : Int) (h : m1 = m2) :
    m1 - m2 = 0 := by
  rw [h, Int.sub_self]

theorem parameter_space_dim_pos (p : Nat) : 0 < p + 1 := Nat.zero_lt_succ p

theorem euclidean_cube_volume_one : (1 : Nat) * 1 = 1 := rfl

theorem sweepout_subcomplex_step (c1 c2 : Nat) (h : c1 <= c2) :
    c1 <= c2 + 1 :=
  Nat.le_trans h (Nat.le_succ c2)

theorem weyl_constant_positive (a v : Int) (ha : 0 < a) (hv : 0 < v) :
    0 < a * v :=
  Int.mul_pos ha hv

theorem almgren_ext_lip_bound (c v : Int) (hc : 0 <= c) (hv : 0 <= v) :
    0 <= c * v :=
  Int.mul_nonneg hc hv

theorem volume_perturbation_rho_nonneg (r : Int) (hr : 0 <= r) :
    0 <= r + 0 := by
  rw [Int.add_zero]
  exact hr

theorem pullback_cochain_degree_add (k1 k2 : Nat) :
    k1 + k2 = k2 + k1 :=
  Nat.add_comm k1 k2

theorem boundary_slice_assoc (a b c : Nat) :
    (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem zero_sweepout_trivial_mass : (0 : Int) * 1 = 0 := rfl

end WeylPwidthKcycles
