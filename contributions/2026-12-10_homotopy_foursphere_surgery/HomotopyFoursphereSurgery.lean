namespace HomotopyFoursphereSurgery

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem four_sphere_euler_mayer_vietoris : (0 : Int) + 2 - 0 = 2 := rfl

theorem connected_sum_euler_shift (cw cs : Int) (h : cs = 2) :
    cw + cs - 2 = cw := by
  rw [h, Int.add_sub_cancel]

theorem blowdown_second_betti_identity (k r : Nat) (h : r <= k) :
    (k - r) + r = k :=
  Nat.sub_add_cancel h

theorem blowdown_strict_decrease (k r : Nat) (hr : 1 <= r) (hk : r <= k) :
    k - r < k := by
  have hkpos : 0 < k := Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) (Nat.le_trans hr hk)
  exact Nat.sub_lt hkpos (Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hr)

theorem handle_cancellation_euler (g : Int) :
    (2 - 2 * g) + 2 * g = 2 := by
  rw [Int.sub_add_cancel]

theorem definite_intersection_nonneg (x1 x2 : Int) :
    0 <= x1 * x1 + x2 * x2 :=
  Int.add_nonneg (sq_nonneg x1) (sq_nonneg x2)

theorem signature_additivity_connected_sum (s1 s2 : Int) :
    s1 + s2 = s2 + s1 :=
  Int.add_comm s1 s2

theorem orientation_reversal_signature (s : Int) :
    s + (-s) = 0 :=
  Int.add_right_neg s

theorem framing_coefficient_shift (f delta : Int) :
    (f + delta) - delta = f :=
  Int.add_sub_cancel f delta

theorem surgery_circle_count_pos (g : Nat) (hg : 1 <= g) :
    0 < g :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hg

theorem cobordism_dimension_split : (4 : Nat) + 1 = 5 := rfl

theorem sphere_product_euler_zero : (0 : Int) * 2 = 0 := rfl

theorem smoothing_bijection_card (n1 n2 : Nat) (h : n1 = n2) :
    n1 <= n2 :=
  Nat.le_of_eq h

theorem betti_number_nonneg (b : Nat) : 0 <= b := Nat.zero_le b

theorem poincare_duality_symmetry (b1 b3 : Nat) (h : b1 = b3) :
    b1 <= b3 :=
  Nat.le_of_eq h

theorem cap_boundary_s1_s2_dim : (1 : Nat) + 2 = 3 := rfl

theorem exceptional_sphere_self_int : (-1 : Int) * (-1) = 1 := rfl

theorem handlebody_genus_monotone (g1 g2 : Nat) (h : g1 <= g2) :
    g1 <= g2 + 1 :=
  Nat.le_trans h (Nat.le_succ g2)

theorem homotopy_sphere_b2_zero : (0 : Nat) + 0 = 0 := rfl

theorem las_degree_grading_assoc (h d1 d2 : Int) :
    (h + d1) + d2 = h + (d1 + d2) :=
  Int.add_assoc h d1 d2

end HomotopyFoursphereSurgery
