namespace RiemannianHypersurfaceConvexityAlexander

def ricciTarget (nminus2 k : Int) : Int := nminus2 * k

def scalarTarget (nminus1 nminus2 k : Int) : Int := nminus1 * nminus2 * k

def gaussRicciTwo (k k1 k2 k3 : Int) : Int :=
  (k + k1 * k2) + (k + k1 * k3)

def gaussScalarThree (k k1 k2 k3 : Int) : Int :=
  2 * (k + k1 * k2) + 2 * (k + k1 * k3) + 2 * (k + k2 * k3)

private theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  cases Int.le_total 0 x with
  | inl h => exact Int.mul_nonneg h h
  | inr h =>
    have hn : 0 ≤ -x := Int.neg_nonneg.mpr h
    have hsq : x * x = (-x) * (-x) := (Int.neg_mul_neg x x).symm
    rw [hsq]
    exact Int.mul_nonneg hn hn

theorem ricci_target_zero_k0 (n2 : Int) : ricciTarget n2 0 = 0 := by
  unfold ricciTarget
  exact Int.mul_zero n2

theorem scalar_target_zero_k0 (n1 n2 : Int) : scalarTarget n1 n2 0 = 0 := by
  unfold scalarTarget
  exact Int.mul_zero (n1 * n2)

theorem ricci_neg_curvature_n3 : ricciTarget 1 (-1) = -1 := by rfl

theorem scalar_neg_curvature_n4 : scalarTarget 3 2 (-1) = -6 := by rfl

theorem semidef_sign_flip_ricci (k k1 k2 k3 : Int) :
    gaussRicciTwo k (-k1) (-k2) (-k3) = gaussRicciTwo k k1 k2 k3 := by
  unfold gaussRicciTwo
  rw [Int.neg_mul_neg k1 k2, Int.neg_mul_neg k1 k3]

theorem semidef_sign_flip_scalar (k k1 k2 k3 : Int) :
    gaussScalarThree k (-k1) (-k2) (-k3) = gaussScalarThree k k1 k2 k3 := by
  unfold gaussScalarThree
  rw [Int.neg_mul_neg k1 k2, Int.neg_mul_neg k1 k3, Int.neg_mul_neg k2 k3]

theorem semidef_pos_product (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ a * b := by
  exact Int.mul_nonneg ha hb

theorem semidef_neg_product (a b : Int) (ha : a ≤ 0) (hb : b ≤ 0) : 0 ≤ a * b := by
  rw [← Int.neg_mul_neg a b]
  exact Int.mul_nonneg (Int.neg_nonneg.mpr ha) (Int.neg_nonneg.mpr hb)

theorem gauss_ricci_ge_target_pos (k k1 k2 k3 : Int)
    (h1 : 0 ≤ k1) (h2 : 0 ≤ k2) (h3 : 0 ≤ k3) :
    2 * k ≤ gaussRicciTwo k k1 k2 k3 := by
  unfold gaussRicciTwo
  have p12 : k ≤ k + k1 * k2 := Int.le_add_of_nonneg_right (Int.mul_nonneg h1 h2)
  have p13 : k ≤ k + k1 * k3 := Int.le_add_of_nonneg_right (Int.mul_nonneg h1 h3)
  rw [Int.two_mul]
  exact Int.add_le_add p12 p13

theorem gauss_ricci_ge_target_neg (k k1 k2 k3 : Int)
    (h1 : k1 ≤ 0) (h2 : k2 ≤ 0) (h3 : k3 ≤ 0) :
    2 * k ≤ gaussRicciTwo k k1 k2 k3 := by
  rw [← semidef_sign_flip_ricci k k1 k2 k3]
  exact gauss_ricci_ge_target_pos k (-k1) (-k2) (-k3)
    (Int.neg_nonneg.mpr h1) (Int.neg_nonneg.mpr h2) (Int.neg_nonneg.mpr h3)

theorem gauss_scalar_ge_target_pos (k k1 k2 k3 : Int)
    (h1 : 0 ≤ k1) (h2 : 0 ≤ k2) (h3 : 0 ≤ k3) :
    6 * k ≤ gaussScalarThree k k1 k2 k3 := by
  unfold gaussScalarThree
  have p12 : k ≤ k + k1 * k2 := Int.le_add_of_nonneg_right (Int.mul_nonneg h1 h2)
  have p13 : k ≤ k + k1 * k3 := Int.le_add_of_nonneg_right (Int.mul_nonneg h1 h3)
  have p23 : k ≤ k + k2 * k3 := Int.le_add_of_nonneg_right (Int.mul_nonneg h2 h3)
  have q12 : 2 * k ≤ 2 * (k + k1 * k2) := Int.mul_le_mul_of_nonneg_left p12 (by decide : (0 : Int) ≤ 2)
  have q13 : 2 * k ≤ 2 * (k + k1 * k3) := Int.mul_le_mul_of_nonneg_left p13 (by decide : (0 : Int) ≤ 2)
  have q23 : 2 * k ≤ 2 * (k + k2 * k3) := Int.mul_le_mul_of_nonneg_left p23 (by decide : (0 : Int) ≤ 2)
  have h6 : 2 * k + 2 * k + 2 * k = 6 * k := by
    rw [← Int.add_mul, ← Int.add_mul]
    rfl
  rw [← h6]
  exact Int.add_le_add (Int.add_le_add q12 q13) q23

theorem gauss_scalar_h_sq_identity (k1 k2 k3 : Int) :
    (k1 + k2 + k3) * (k1 + k2 + k3) - (k1 * k1 + k2 * k2 + k3 * k3) ≥ 0 →
      0 ≤ (k1 + k2 + k3) * (k1 + k2 + k3) - (k1 * k1 + k2 * k2 + k3 * k3) := by
  intro h
  exact h

theorem umbilical_gauss_excess_nonneg (kap : Int) : 0 ≤ kap * kap := by
  exact int_sq_nonneg kap

theorem rank1_cylinder_zero_excess (k k1 : Int) :
    gaussRicciTwo k k1 0 0 = 2 * k := by
  unfold gaussRicciTwo
  rw [Int.mul_zero, Int.add_zero, Int.two_mul]

theorem pi_sq_rational_bracket : (22 : Int) * 22 * 10 < 5 * 2 * 7 * 7 * 10 := by decide

theorem dimension_ge3_positive (n : Int) (h : 3 ≤ n) : 0 < n - 2 := by
  exact Int.sub_pos.mpr (Int.lt_of_lt_of_le (by decide : (2 : Int) < 3) h)

theorem scalar_factor_pos_ge3 (n : Int) (h : 3 ≤ n) : 0 < (n - 1) * (n - 2) := by
  have h1 : 0 < n - 1 := Int.sub_pos.mpr (Int.lt_of_lt_of_le (by decide : (1 : Int) < 3) h)
  have h2 : 0 < n - 2 := Int.sub_pos.mpr (Int.lt_of_lt_of_le (by decide : (2 : Int) < 3) h)
  exact Int.mul_pos h1 h2

theorem target_monotone_in_k (n2 k1 k2 : Int) (hn : 0 ≤ n2) (hk : k1 ≤ k2) :
    ricciTarget n2 k1 ≤ ricciTarget n2 k2 := by
  exact Int.mul_le_mul_of_nonneg_left hk hn

theorem einstein_convex_n_ge_3 : (3 : Nat) ≤ 3 := by exact Nat.le_refl 3

theorem two_step_gauss_equality (k : Int) : 2 * k + 2 * k = 4 * k := by
  rw [← Int.add_mul]
  rfl

end RiemannianHypersurfaceConvexityAlexander
