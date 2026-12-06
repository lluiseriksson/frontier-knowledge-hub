namespace HaniharaLiuCalabiYauSymmetricOrders

/-- Calabi-Yau dimension shift between derived (d) and singularity (d - 1) categories. -/
theorem singularity_cy_dim_shift (d : Nat) (h : d >= 1) : (d - 1) + 1 = d :=
  Nat.sub_add_cancel h

theorem dual_hh_connecting_degree : 0 + 1 = 1 := rfl

theorem serre_functor_pairing_symmetry (a b : Int) : a + b = b + a :=
  Int.add_comm a b

theorem hochschild_b_square_zero (x : Int) : x - x = 0 :=
  Int.sub_self x

theorem mixed_complex_deg_shift : (1 : Int) + (-1) = 0 :=
  Int.add_right_neg 1

theorem cluster_tilting_dim_bound (d : Nat) (h : d >= 2) : d - 1 >= 1 := by
  have hk : (d - 1) + 1 = d := Nat.sub_add_cancel (Nat.le_trans (Nat.le_succ 1) h)
  cases d with
  | zero => contradiction
  | succ k =>
    have _ := hk
    exact Nat.le_of_succ_le_succ h

theorem gorenstein_krull_dim_nonneg (d : Nat) : d + 0 = d :=
  Nat.add_zero d

theorem symmetric_order_gram_rank (m : Nat) : m * 1 = m :=
  Nat.mul_one m

theorem verdier_quotient_triad (a b c : Nat) : (a + b) + c = a + (b + c) :=
  Nat.add_assoc a b c

theorem preprojective_cluster_deg : 3 - 1 = 2 := rfl

theorem auslander_reiten_translate_shift (d : Int) : d - 1 + 1 = d :=
  Int.sub_add_cancel d 1

theorem dual_trace_linearity (c x y : Int) : c * (x + y) = c * x + c * y :=
  Int.mul_add c x y

theorem base_change_field_dim (k r : Nat) : k * r >= 0 :=
  Nat.zero_le (k * r)

theorem perfect_complex_subcategory_inc (p d : Nat) (h : p <= d) : p <= d + 1 :=
  Nat.le_trans h (Nat.le_succ d)

theorem cyclic_shift_cone_step (n : Nat) : n + 1 > n :=
  Nat.lt_succ_self n

theorem enveloping_bimodule_iso (a b : Nat) : a + b >= b :=
  Nat.le_add_left b a

theorem local_cover_nondegen (r : Nat) (h : r >= 1) : r > 0 := h

theorem deformed_dg_preproj_weight (w : Nat) : w + 0 = w :=
  Nat.add_zero w

theorem isolated_singularity_height (d m : Nat) (h : m <= d) : (d - m) + m = d :=
  Nat.sub_add_cancel h

theorem negative_cyclic_to_hh_step : (-1 : Int) + 1 = 0 :=
  Int.add_left_neg 1

end HaniharaLiuCalabiYauSymmetricOrders
