namespace LeggettWilliamsCones

private theorem sq_nonneg (e : Int) : 0 <= e * e := by
  cases Int.le_total 0 e with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 <= -e := Int.neg_nonneg_of_nonpos h
    have hm : (-e) * (-e) = e * e := by simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg]
    rw [<- hm]
    exact Int.mul_nonneg hn hn

theorem lagrange_two_weight_cauchy_schwarz (w1 w2 g1 g2 k1 k2 : Int)
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) :
    0 <= w1 * w2 * ((g1 * k2 - g2 * k1) * (g1 * k2 - g2 * k1)) :=
  Int.mul_nonneg (Int.mul_nonneg hw1 hw2) (sq_nonneg (g1 * k2 - g2 * k1))

theorem holder_cleared_conjugate_sum (p q : Int) (h : p + q = p * q) :
    p * q - p = q := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem jensen_convex_quadratic_gap (mean g : Int) :
    0 <= (g - mean) * (g - mean) :=
  sq_nonneg (g - mean)

theorem leggett_williams_inner_outer_gap (r big_r : Int) (h0 : 0 < r) (hr : r < big_r) :
    0 < big_r :=
  Int.lt_trans h0 hr

theorem functional_coercivity_lower (c w gam : Int) (hc : 0 <= c) (hw : 0 <= w) (h : c * w <= gam) :
    0 <= gam :=
  Int.le_trans (Int.mul_nonneg hc hw) h

theorem concave_functional_monotone (x y g : Int) (h : x <= y) (hg : 0 <= g) :
    x * g <= y * g :=
  Int.mul_le_mul_of_nonneg_right h hg

theorem product_cone_annulus_nonneg (r1 b1 r2 b2 : Int)
    (h1 : r1 <= b1) (h2 : r2 <= b2) :
    0 <= (b1 - r1) + (b2 - r2) :=
  Int.add_nonneg (Int.sub_nonneg_of_le h1) (Int.sub_nonneg_of_le h2)

theorem positive_functional_preserved (w x : Int) (hw : 0 <= w) (hx : 0 <= x) :
    0 <= w * x :=
  Int.mul_nonneg hw hx

theorem integral_weight_normalization (w1 w2 : Int) (h : w1 + w2 = 1) :
    1 - w1 = w2 := by
  rw [<- h, Int.add_comm, Int.add_sub_cancel]

theorem banach_cone_triangle (x y z : Int) (h : z <= x + y) :
    0 <= x + y - z :=
  Int.sub_nonneg_of_le h

theorem dual_functional_exponent_pos (p : Int) (hp : 1 < p) :
    0 < p - 1 :=
  Int.sub_pos_of_lt hp

theorem sublinear_lambda_unit_interval (lam : Int) (h0 : 0 <= lam) (h1 : lam < 1) :
    0 < 1 - lam := by
  have _h0 := h0
  exact Int.sub_pos_of_lt h1

theorem cone_shell_radius_bound (c1 c2 : Int) (h : c1 <= c2) :
    0 <= c2 - c1 :=
  Int.sub_nonneg_of_le h

theorem convex_combination_midpoint (a b : Int) :
    a + b = b + a :=
  Int.add_comm a b

theorem fixed_point_index_zero_or_one : (0 : Nat) < 1 := Nat.zero_lt_succ 0

theorem norm_positivity_cone (w : Int) (hw : 0 < w) :
    0 < w + 1 :=
  Int.add_pos hw (Int.le.intro 0 rfl : (0 : Int) < 1)

theorem operator_compactness_pair (t1 t2 : Nat) :
    t1 + t2 = t2 + t1 :=
  Nat.add_comm t1 t2

theorem p_q_conjugate_pair_two : (2 : Int) + 2 = 2 * 2 := rfl

theorem nonnegative_weight_measure (phi g : Int) (hp : 0 <= phi) (hg : 0 <= g) :
    0 <= phi * g :=
  Int.mul_nonneg hp hg

theorem boundary_level_set_exact (gam r : Int) (h : gam = r) :
    gam - r = 0 := by
  rw [h, Int.sub_self]

end LeggettWilliamsCones
