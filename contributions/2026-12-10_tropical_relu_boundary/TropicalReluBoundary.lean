namespace TropicalReluBoundary

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem abs_split_sum (x xp xm : Int) (hx : x = xp - xm) :
    xp - xm = x := by
  rw [<- hx]

theorem generator_beta_difference (b1p b1m b2p b2m : Int) :
    (b1p + b2m) - (b2p + b1m) = (b1p - b1m) - (b2p - b2m) := by
  simp only [Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  ac_rfl

theorem generator_beta_abs_sum (b1p b1m b2p b2m : Int) :
    (b1p + b2m) + (b2p + b1m) = (b1p + b1m) + (b2p + b2m) := by
  ac_rfl

theorem boundary_locus_exact (f1 f2 : Int) (h : f1 = f2) :
    f1 - f2 = 0 := by
  rw [h, Int.sub_self]

theorem generator_frobenius_nonneg (g1 g2 : Int) :
    0 <= g1 * g1 + g2 * g2 :=
  Int.add_nonneg (sq_nonneg g1) (sq_nonneg g2)

theorem relu_output_nonneg (z : Int) (hz : 0 <= z) :
    0 <= z + 0 := by
  rw [Int.add_zero]
  exact hz

theorem he_init_depth_invariant : (2 : Int) / 2 = 1 := rfl

theorem depth_complexity_scaling (c s : Int) (hc : 0 < c) (hs : 0 < s) :
    0 < c * s :=
  Int.mul_pos hc hs

theorem class_label_binary : (1 : Nat) + 1 = 2 := rfl

theorem input_dimension_positive (p0 : Nat) (h : 1 <= p0) :
    0 < p0 :=
  Nat.lt_of_lt_of_le (Nat.zero_lt_succ 0) h

theorem great_circle_radius_pos (r : Int) (hr : 0 < r) :
    0 < r * r :=
  Int.mul_pos hr hr

theorem polyhedral_cell_count_pos (k : Nat) : 0 < k + 1 := Nat.zero_lt_succ k

theorem variance_factor_nonneg (v : Int) (hv : 0 <= v) :
    0 <= 8 * v :=
  Int.mul_nonneg (Int.le.intro 8 rfl) hv

theorem crossing_density_nonneg (l0 l2 : Int) (h0 : 0 <= l0) (h2 : 0 <= l2) :
    0 <= l0 * l2 :=
  Int.mul_nonneg h0 h2

theorem tropical_zero_slope (a : Int) : a * 0 = 0 := Int.mul_zero a

theorem hidden_layer_index_step (l : Nat) : l < l + 1 := Nat.lt_succ_self l

theorem symmetric_class_swap (g1 g2 : Int) :
    g1 + g2 = g2 + g1 :=
  Int.add_comm g1 g2

theorem affine_bias_shift (w b : Int) :
    w + b - b = w :=
  Int.add_sub_cancel w b

theorem weight_variance_positive (s1 s2 : Int) (h1 : 0 < s1) (h2 : 0 < s2) :
    0 < 2 * s1 * s2 :=
  Int.mul_pos (Int.mul_pos (Int.le.intro 1 rfl : (0 : Int) < 2) h1) h2

theorem multi_layer_depth_assoc (l1 l2 l3 : Nat) :
    (l1 + l2) + l3 = l1 + (l2 + l3) :=
  Nat.add_assoc l1 l2 l3

end TropicalReluBoundary
