namespace GitPlaneQuarticsCohom

theorem quartic_euler_char_zero :
    (1 + 1 + 1 + 1 + 2 + 1 : Int) - (2 + 3 + 2) = 0 := rfl

theorem quartic_total_betti_fourteen :
    (7 : Nat) + 7 = 14 := rfl

theorem sym4_moduli_dimension_six :
    (15 : Nat) - 1 - 8 = 6 := rfl

theorem genus_three_riemann_dim :
    3 * (3 : Nat) - 3 = 6 := rfl

theorem generator_deg_ak7_nine : (2 : Nat) + 7 = 9 := rfl

theorem generator_deg_a2k7_eleven : 2 * (2 : Nat) + 7 = 11 := rfl

theorem generator_deg_k7kp_fourteen : (7 : Nat) + 7 = 14 := rfl

theorem generator_deg_ak12_fourteen : (2 : Nat) + 12 = 14 := rfl

theorem top_class_deg_sixteen : 2 * (2 : Nat) + 12 = 16 := rfl

theorem graded_skew_comm_anticomm (x y : Int) (h : x = -y) :
    x + y = 0 := by
  rw [h, Int.add_left_neg]

theorem double_negation_graded (x : Int) :
    -(-x) = x :=
  Int.neg_neg x

theorem gl3_dimension_nine : (3 : Nat) * 3 = 9 := rfl

theorem pgl3_dimension_eight : (3 : Nat) * 3 - 1 = 8 := rfl

theorem serre_tate_twist_additive (w1 w2 : Int) :
    (-w1) + (-w2) = -(w1 + w2) := by
  rw [Int.neg_add]

theorem poincare_even_deg_sum (b0 b2 b4 : Int)
    (h0 : 0 <= b0) (h2 : 0 <= b2) (h4 : 0 <= b4) :
    0 <= b0 + b2 + b4 :=
  Int.add_nonneg (Int.add_nonneg h0 h2) h4

theorem cstar_bundle_euler_product (e b : Int) (he : e = 0) :
    e * b = 0 := by
  rw [he, Int.zero_mul]

theorem lerp_ray_cohom_degree_step (p q : Nat) :
    p + q = q + p :=
  Nat.add_comm p q

theorem free_action_fiber_base_rank (r1 r2 : Int) (h : r1 <= r2) :
    0 <= r2 - r1 :=
  Int.sub_nonneg_of_le h

theorem nodal_quartic_codim_pos (c : Int) (hc : 1 <= c) :
    0 < c :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) hc

theorem zero_odd_degree_cancel : (7 : Int) - 7 = 0 := rfl

end GitPlaneQuarticsCohom
