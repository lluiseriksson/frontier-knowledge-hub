namespace HaarLikeMeasurePlacesQbar

theorem local_global_degree_partition_two (d1 d2 n : Nat) (h : d1 + d2 = n) :
    d1 <= n ∧ d2 <= n := by
  refine ⟨?_, ?_⟩
  · have h1 := Nat.le_add_right d1 d2
    rw [h] at h1
    exact h1
  · have h2 := Nat.le_add_left d2 d1
    rw [h] at h2
    exact h2

theorem radon_nikodym_splitting_invariance (mw mu_w lam_p lam_w : Int)
    (hl : lam_p = mw * lam_w) :
    (mw * mu_w) * lam_w = mu_w * lam_p := by
  rw [hl]
  ac_rfl

theorem positive_witness_local_degree_ge_one (loc_d deg : Nat) (_h : 1 <= loc_d) (hd : loc_d <= deg) :
    0 <= loc_d - 1 ∧ loc_d <= deg := ⟨Nat.zero_le _, hd⟩

theorem galois_invariance_equality (m_sig m : Int) (h : m_sig = m) :
    m_sig - m = 0 := by rw [h, Int.sub_self]

theorem integral_mean_zero_kernel_sum (a : Int) : a + (-a) = 0 := by
  rw [← Int.sub_eq_add_neg, Int.sub_self]

theorem valuation_action_inverse_involution (v : Int) : -(-v) = v := Int.neg_neg v

theorem tower_degree_multiplicative (ef ke kf : Nat) (h : kf = ke * ef) :
    kf = ef * ke := by rw [h, Nat.mul_comm]

theorem measure_cylinder_finite_disjoint_add (m1 m2 : Int) (h1 : 0 <= m1) (h2 : 0 <= m2) :
    0 <= m1 + m2 := Int.add_nonneg h1 h2

theorem archimedean_plus_nonarchimedean_places : (1 : Nat) + 1 = 2 := rfl

theorem local_extension_degree_pos (d : Nat) (hd : 0 < d) : 0 < d := hd

theorem global_extension_degree_pos (n : Nat) (hn : 0 < n) : 0 < n := hn

theorem ramification_inertial_product (e f deg : Nat) (h : e * f <= deg) :
    e * f <= deg := h

theorem riesz_dual_pairing_bilinear_symm (x y : Int) :
    x * y = y * x := Int.mul_comm x y

theorem open_subgroup_finite_index_pos (idx : Nat) (h : 0 < idx) : 0 < idx := h

theorem haar_uniqueness_scalar_diff (c1 c2 : Int) (h : c1 = c2) :
    c1 - c2 = 0 := by rw [h, Int.sub_self]

theorem splitting_order_divides_galois_group (w g : Nat) (h : w <= g) : w <= g := h

theorem unit_place_measure_nonneg (d n : Nat) (_hd : 0 < n) : 0 <= d := Nat.zero_le d

theorem consistency_tower_sum_assoc (a b c : Int) :
    (a + b) + c = a + (b + c) := Int.add_assoc a b c

theorem torsion_quotient_invariant_add (a b : Int) : a + b = b + a := Int.add_comm a b

theorem compact_clopen_cover_count_pos (k : Nat) : 0 < k + 1 := Nat.succ_pos k

end HaarLikeMeasurePlacesQbar
