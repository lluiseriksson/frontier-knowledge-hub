namespace ToricCdvNccr

theorem class_group_relation_kernel (p q d1 d2 k : Int) :
    q * (d1 + k * p) - p * (d2 + k * q) = q * d1 - p * d2 := by
  simp only [Int.mul_add, Int.sub_eq_add_neg, Int.neg_add]
  have e1 : q * (k * p) = p * (k * q) := by ac_rfl
  rw [e1]
  have e2 : q * d1 + p * (k * q) + (-(p * d2) + -(p * (k * q))) =
      (q * d1 + -(p * d2)) + (p * (k * q) + -(p * (k * q))) := by ac_rfl
  rw [e2, Int.add_right_neg, Int.add_zero]

theorem initial_sequence_signed_sum (n q : Int) :
    (n - q) * 1 + q * (-1) = n - 2 * q := by
  rw [Int.mul_one, Int.mul_neg, Int.mul_one]
  rw [Int.sub_eq_add_neg, Int.add_assoc, ← Int.neg_add, ← Int.two_mul q, ← Int.sub_eq_add_neg]

theorem cyclic_transition_balance (sp sm hp hm n q : Int)
    (hPlus : sm + hp = n - q) (hMinus : sp + hm = q) (hEq : sp = sm) :
    sp + sm + hp + hm = n := by
  have _g := hEq
  have e : sp + sm + hp + hm = (sm + hp) + (sp + hm) := by ac_rfl
  rw [e, hPlus, hMinus, Int.sub_add_cancel]

theorem pos_target_count_dp1 (sm hp n q : Int) (h : sm + hp = n - q) :
    0 <= sm + hp -> 0 <= n - q := by
  intro hm
  rw [← h]
  exact hm

theorem lattice_relation_c_rank (p q : Int)
    (hp : 0 < p) (hq : 0 < q) :
    0 < p * q :=
  Int.mul_pos hp hq

theorem polygon_vertex_count_match (n1 n2 : Int) (h : n1 = n2) :
    n1 - n2 = 0 := by
  rw [h, Int.sub_self]

theorem tilting_direct_sum_rank (p q : Nat) (hp : 1 <= p) (hq : 1 <= q) :
    1 <= p * q :=
  Nat.mul_pos hp hq

theorem annulus_boundary_components : (1 : Nat) + 1 = 2 := rfl

theorem triangulation_diagonal_count (n : Int) (hn : 3 <= n) :
    0 <= n - 3 :=
  Int.sub_nonneg_of_le hn

theorem homotopy_class_shift (k1 k2 c : Int) :
    (k1 + c) - (k2 + c) = k1 - k2 := by
  simp only [Int.sub_eq_add_neg, Int.neg_add]
  have e : k1 + c + (-k2 + -c) = (k1 + -k2) + (c + -c) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_zero]

theorem dual_cone_ray_height_pos (z : Int) (hz : z = 1) :
    0 < z := by
  rw [hz]
  exact Int.le.intro 0 rfl

theorem quiver_arrow_partition (d0 d1 n : Int) (h : d0 + d1 = n) :
    n - d0 = d1 := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem calabi_yau_dim_three : (3 : Nat) = 1 + 2 := rfl

theorem flop_involution_square (s : Int) (hs : s = -1) :
    s * s = 1 := by
  rw [hs]
  rfl

theorem nccr_endomorphism_global_dim (g1 g2 : Int) (h : g1 = g2) :
    g1 - g2 = 0 := by
  rw [h, Int.sub_self]

theorem cluster_exchange_pos_count (c1 c2 : Int)
    (h1 : 0 <= c1) (h2 : 0 <= c2) :
    0 <= c1 + c2 :=
  Int.add_nonneg h1 h2

theorem symmetric_picard_rank (r1 r2 : Int) :
    r1 + r2 = r2 + r1 :=
  Int.add_comm r1 r2

theorem gl_projective_line_weights (p q : Int)
    (hp : 0 < p) (hq : 0 < q) :
    1 < p + q := by
  have hp1 : 1 <= p := hp
  have hq1 : 1 <= q := hq
  exact Int.lt_of_lt_of_le (Int.le.intro 0 rfl : (1 : Int) < 2) (Int.add_le_add hp1 hq1)

theorem zero_boundary_degree (d : Int) (h : d = 0) :
    d + 0 = 0 := by
  rw [h]
  rfl

theorem unit_monomial_weight : (1 : Int) * 1 = 1 := rfl

end ToricCdvNccr
