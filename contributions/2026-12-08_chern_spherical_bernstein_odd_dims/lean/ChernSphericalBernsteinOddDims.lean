namespace ChernSphericalBernsteinOddDims

def symTraceSq (l1 l2 : Int) : Int :=
  l1 * l1 + l2 * l2 + (-(l1 + l2)) * (-(l1 + l2))

def oddAmbientDim (k : Nat) : Nat := k + 5

def bernsteinSphereDim (k : Nat) : Nat := k + 4

def quotXSqTimes2 (l1 l3 : Int) : Int := (l1 - l3) * (l1 - l3)

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hsq : x * x = (-x) * (-x) := (Int.neg_mul_neg x x).symm
    rw [hsq]
    exact Int.mul_nonneg hn hn

theorem ambient_dim_k4_eq_9 : oddAmbientDim 4 = 9 := by rfl

theorem sphere_dim_k4_eq_8 : bernsteinSphereDim 4 = 8 := by rfl

theorem ambient_dim_k6_eq_11 : oddAmbientDim 6 = 11 := by rfl

theorem ambient_dim_gt_sphere_dim (k : Nat) :
    bernsteinSphereDim k < oddAmbientDim k := by
  unfold bernsteinSphereDim oddAmbientDim
  exact Nat.add_lt_add_left (by decide : 4 < 5) k

theorem even_k_gives_odd_ambient (m : Nat) :
    oddAmbientDim (2 * m + 4) % 2 = 1 := by
  unfold oddAmbientDim
  have h : 2 * m + 4 + 5 = 2 * (m + 4) + 1 := by
    rw [Nat.mul_add, Nat.add_assoc (2 * m) 8 1, Nat.add_assoc (2 * m) 4 5]
  rw [h, Nat.add_comm (2 * (m + 4)) 1, Nat.add_mul_mod_self_left]

theorem even_k_ge4_gives_ambient_ge9 (k : Nat) (h : 4 ≤ k) :
    9 ≤ oddAmbientDim k := by
  unfold oddAmbientDim
  exact Nat.add_le_add_right h 5

theorem sym_trace_sq_nonneg (l1 l2 : Int) : 0 ≤ symTraceSq l1 l2 := by
  unfold symTraceSq
  exact Int.add_nonneg
    (Int.add_nonneg (int_sq_nonneg l1) (int_sq_nonneg l2))
    (int_sq_nonneg (-(l1 + l2)))

theorem sym_trace_sq_involution_neg (l1 l2 : Int) :
    symTraceSq (-l1) (-l2) = symTraceSq l1 l2 := by
  unfold symTraceSq
  rw [← @Int.neg_add l1 l2, Int.neg_neg]
  have h1 : (-l1) * (-l1) = l1 * l1 := Int.neg_mul_neg l1 l1
  have h2 : (-l2) * (-l2) = l2 * l2 := Int.neg_mul_neg l2 l2
  have h3 : (l1 + l2) * (l1 + l2) = (-(l1 + l2)) * (-(l1 + l2)) :=
    (Int.neg_mul_neg (l1 + l2) (l1 + l2)).symm
  rw [h1, h2, h3]

theorem trace_zero_three_eigenvalues (l1 l2 : Int) :
    l1 + l2 + -(l1 + l2) = 0 := by
  exact Int.add_right_neg (l1 + l2)

theorem cubic_trace_equals_triple_prod_concrete_2_1 :
    (2 : Int) * 2 * 2 + 1 * 1 * 1 + (-3) * (-3) * (-3) = 3 * 2 * 1 * (-3) := by rfl

theorem disc_identity_concrete_2_1 :
    14 * 14 * 14 - 6 * (-18) * (-18) = 2 * ((2 - 1) * (1 - (-3)) * (-3 - 2)) * ((2 - 1) * (1 - (-3)) * (-3 - 2)) := by
  rfl

theorem quotient_norm_concrete_2_1 :
    ((2 - (-3)) * (2 - (-3)) + 3 * (1 * 1)) = 2 * symTraceSq 2 1 := by rfl

theorem quotient_norm_boundary_degenerate_1_1 :
    ((1 - (-2)) * (1 - (-2)) + 3 * (1 * 1)) = 2 * symTraceSq 1 1 := by rfl

theorem cubic_disc_boundary_vanishes_1_1 :
    6 * 6 * 6 - 6 * (-6) * (-6) = 0 := by rfl

theorem spline_d_k8_frac : 3 < 8 - 1 := by decide

theorem spline_d_k_monotone (k1 k2 : Nat) (h : k1 ≤ k2) :
    k1 - 1 ≤ k2 - 1 := by
  exact Nat.sub_le_sub_right h 1

theorem cohomogeneity_three_so3_ok : 5 - 3 = 2 := by rfl

theorem hsiang_trace_scalar_split (trU t : Int) :
    trU + t * t = t * t + trU := by
  exact Int.add_comm trU (t * t)

theorem quot_x_sq_nonneg (l1 l3 : Int) : 0 ≤ quotXSqTimes2 l1 l3 := by
  unfold quotXSqTimes2
  exact int_sq_nonneg (l1 - l3)

theorem involution_double_neg_preserves_t (t : Int) : -(-t) = t := by
  exact Int.neg_neg t

end ChernSphericalBernsteinOddDims
