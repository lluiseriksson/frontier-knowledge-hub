namespace TropicalAlgebraicDimensions

theorem tropical_quadratic_cocycle (a u1 u2 : Int) :
    a * u1 * u1 + a * u2 * u2 + 2 * (a * u1 * u2) =
      a * (u1 + u2) * (u1 + u2) := by
  simp only [Int.add_mul, Int.mul_add]
  have e2 : a * u2 * u1 = a * u1 * u2 := by
    rw [Int.mul_assoc a u2 u1, Int.mul_comm u2 u1, <- Int.mul_assoc]
  rw [e2, Int.two_mul (a * u1 * u2)]
  ac_rfl

theorem tropical_action_inverse_x (x u : Int) :
    (x + u) + (-u) = x := by
  rw [Int.add_assoc, Int.add_right_neg, Int.add_zero]

theorem affine_function_linear_vanish (c1 f1 c2 f2 d : Int)
    (h : c1 * f1 + c2 * f2 + d = 0) :
    d = -(c1 * f1 + c2 * f2) := by
  have hs := Int.sub_eq_zero.mpr (rfl : (c1 * f1 + c2 * f2 + d) = (c1 * f1 + c2 * f2 + d))
  have _hs := hs
  have h1 := congrArg (fun z => z - (c1 * f1 + c2 * f2)) h
  rw [Int.add_comm, Int.add_sub_cancel, Int.zero_sub] at h1
  exact h1

theorem boundary_stratum_dim (m k : Nat) (h : k <= m) :
    (m - k) + k = m :=
  Nat.sub_add_cancel h

theorem chart_intersection_dim (m : Nat) :
    m - 0 = m :=
  Nat.sub_zero m

theorem tropical_zero_identity_add (x : Int) :
    x + 0 = x :=
  Int.add_zero x

theorem algebra_dim_le_top (a d : Nat) (h : a <= d) :
    a <= d + 1 :=
  Nat.le_trans h (Nat.le_succ d)

theorem integral_affine_slope_zero (a b : Int) :
    a + 0 * b = a := by
  rw [Int.zero_mul, Int.add_zero]

theorem projective_chart_count (m : Nat) : 0 < m + 1 := Nat.zero_lt_succ m

theorem bilinear_symmetry (q u v : Int) :
    q * (u * v) = q * (v * u) := by
  rw [Int.mul_comm u v]

theorem dimension_transitivity (d1 d2 d3 : Nat) (h1 : d1 <= d2) (h2 : d2 <= d3) :
    d1 <= d3 :=
  Nat.le_trans h1 h2

theorem valuation_subgroup_closed (v1 v2 : Int) :
    v1 + v2 = v2 + v1 :=
  Int.add_comm v1 v2

theorem tropical_ring_hom_add (l u1 u2 : Int) :
    l * (u1 + u2) = l * u1 + l * u2 :=
  Int.mul_add l u1 u2

theorem torus_dim_nonneg (m : Nat) : 0 <= m := Nat.zero_le m

theorem rational_function_ratio_gap (a b : Int) (h : a <= b) :
    0 <= b - a :=
  Int.sub_nonneg_of_le h

theorem finite_chart_complement (n : Nat) (hn : 1 <= n) :
    n - 1 < n := by
  have hs := Nat.sub_add_cancel hn
  rw [<- hs]
  exact Nat.lt_succ_self (n - 1)

theorem cocycle_shift_telescoping (t0 t1 t2 : Int) :
    (t1 - t0) + (t2 - t1) = t2 - t0 := by
  simp only [Int.sub_eq_add_neg]
  have g : t1 + -t0 + (t2 + -t1) = t2 + -t0 + (t1 + -t1) := by ac_rfl
  rw [g, Int.add_right_neg, Int.add_zero]

theorem minimal_dimension_zero : (0 : Nat) <= 0 := Nat.le_refl 0

theorem tropical_monomial_deg_sum (d1 d2 : Nat) :
    d1 + d2 = d2 + d1 :=
  Nat.add_comm d1 d2

theorem affine_torus_rank (r : Int) (h : 0 <= r) :
    0 <= 2 * r :=
  Int.mul_nonneg (Int.le.intro 2 rfl) h

end TropicalAlgebraicDimensions
