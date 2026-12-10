namespace LsCatCompleteLie

theorem homotopy_fibre_cat_bound (catf cata : Nat) (h : catf <= cata + 1) :
    catf <= cata + 2 :=
  Nat.le_trans h (Nat.le_succ (cata + 1))

theorem nilpotency_exponent_step (n : Nat) : n < n + 1 := Nat.lt_succ_self n

theorem filtration_bracket_depth (p q : Nat) (hp : 1 <= p) :
    q < p + q := by
  have h1 : 1 <= p := hp
  have h2 := Nat.add_le_add_right h1 q
  rw [Nat.add_comm 1 q] at h2
  exact h2

theorem filtration_nesting_reverse (m n : Nat) (h : m <= n) :
    0 <= n - m := by
  have _h := h
  exact Nat.zero_le (n - m)

theorem cdga_graded_comm_deg_add (p q : Nat) :
    p + q = q + p :=
  Nat.add_comm p q

theorem suspension_degree_shift (d : Int) :
    (d + 1) - 1 = d :=
  Int.add_sub_cancel d 1

theorem differential_square_zero (d2 : Int) (h : d2 = 0) :
    d2 * d2 = 0 := by
  rw [h, Int.zero_mul]

theorem coalgebra_dual_dim_equal (d1 d2 : Nat) (h : d1 = d2) :
    d1 <= d2 :=
  Nat.le_of_eq h

theorem elementary_n_fibre_tower (k n : Nat) (h : k <= n) :
    (n - k) + k = n :=
  Nat.sub_add_cancel h

theorem complete_lie_degree_pos (n : Nat) : 0 < n + 1 := Nat.zero_lt_succ n

theorem rational_homotopy_euler_alt (c0 c1 : Int) :
    c0 - c1 = -(c1 - c0) := by
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  ac_rfl

theorem retraction_section_id (x : Int) :
    x + 0 = x :=
  Int.add_zero x

theorem profinite_truncation_order (n : Nat) (hn : 1 <= n) :
    0 < n :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) hn

theorem leibniz_sign_square : (-1 : Int) * (-1) = 1 := rfl

theorem bracket_jacobi_cyclic_sum (a b c : Int)
    (h : a + b + c = 0) :
    a + (b + c) = 0 := by
  rw [<- Int.add_assoc, h]

theorem connected_cdga_h0_dim : (1 : Nat) = 1 := rfl

theorem model_cat_cofibrant_step (c : Nat) : c <= c + 1 := Nat.le_succ c

theorem inverse_limit_cone_compat (x y : Int) (h : x = y) :
    x - y = 0 := by
  rw [h, Int.sub_self]

theorem spectral_sequence_page_step (r : Nat) : r + 1 = 1 + r := Nat.add_comm r 1

theorem graded_tensor_assoc (d1 d2 d3 : Nat) :
    (d1 + d2) + d3 = d1 + (d2 + d3) :=
  Nat.add_assoc d1 d2 d3

end LsCatCompleteLie
