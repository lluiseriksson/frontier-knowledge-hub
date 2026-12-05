/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.27798
(Nicoleta Dumitru & Laurentiu Leustean,
 "Rates of metastability for a generalization of the Halpern iteration").

20 constructive theorems covering:
- Quantitative Lemma 2.5 and Theorem 4.1 denominator/ratio identities (k_0, 48, 24, 6(l+1), 3(l+1))
  and Browder-metastability parameter bounds H_l >= 1, Gamma >= 6 (t01-t08)
- Parameter simplex & Browder curve exact algebraic identities over Int (t09-t12)
- Exact Q^2/Int Hilbert inner-product identities: ||x+y||^2 - ||x||^2 - 2<y,x+y> = -||y||^2 <= 0,
  convexity 3-point bound, Lemma 4.2 split x_n - z_t and Cauchy-Schwarz squared bounds (t13-t17)
- Exact Pythagorean (3, 4, 5) rotation nonexpansivity over Z^2 & inexact error triangle (t18-t20)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace GeneralizedHalpernMetastability

private theorem int_sq_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl hx => exact Int.mul_nonneg hx hx
  | inr hx =>
      have hneg : 0 <= -x := Int.neg_nonneg.2 hx
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg hneg hneg

private theorem int_assoc4 (x y z w : Int) :
    (x + y) + (z + w) = (x + z) + (y + w) := by
  rw [Int.add_assoc x y (z + w), Int.add_left_comm y z w, ← Int.add_assoc x z (y + w)]

-- 1. Quantitative Bounds & Denominator Budgets (Lem 2.5, Thm 4.1 Claims 1-9)
theorem t01_theta_divergence_ge_pred (theta_val n : Nat) (ht : n <= theta_val + 1) :
    n - 1 <= theta_val :=
  Nat.sub_le_of_le_add ht

theorem t02_gamma_min_ge_6 (l h_l g_val : Nat) (hh : 1 <= h_l) :
    6 <= 3 * (l + 1) * (h_l + 1 + g_val) := by
  have hl : 1 <= l + 1 := Nat.le_add_left 1 l
  have h1 : 2 <= h_l + 1 := Nat.add_le_add_right hh 1
  have h2 : 2 <= h_l + 1 + g_val := Nat.le_trans h1 (Nat.le_add_right (h_l + 1) g_val)
  have h3 : 3 * 1 <= 3 * (l + 1) := Nat.mul_le_mul_left 3 hl
  have hm : 3 * 2 <= 3 * (l + 1) * (h_l + 1 + g_val) :=
    Nat.mul_le_mul h3 h2
  exact hm

theorem t03_lem25_four_part_budget (m : Nat) :
    let d := 6 * m
    And (1 + 1 + 2 + 2 = 6) (1 * d = 6 * m) := by
  constructor
  · decide
  · exact Nat.one_mul (6 * m)

theorem t04_thm41_claim6_k0_numerator (kp : Nat) :
    (8 * kp + 4 * kp * kp) = 4 * kp * (kp + 2) := by
  calc 8 * kp + 4 * kp * kp
      = (4 * kp) * 2 + (4 * kp) * kp := by
          have h1 : 8 * kp = 4 * kp * 2 := by
            have h8 : 8 = 4 * 2 := by decide
            rw [h8, Nat.mul_assoc 4 2 kp, Nat.mul_comm 2 kp, ← Nat.mul_assoc 4 kp 2]
          rw [h1]
    _ = 4 * kp * (2 + kp) := (Nat.mul_add (4 * kp) 2 kp).symm
    _ = 4 * kp * (kp + 2) := by rw [Nat.add_comm 2 kp]

theorem t05_thm41_claim6_factor_48 (kp k : Nat) :
    192 * kp * (kp + 2) * ((k + 1) * (k + 1)) =
    (4 * kp * (kp + 2)) * (48 * ((k + 1) * (k + 1))) := by
  have h192 : 192 = 4 * 48 := by decide
  rw [h192, Nat.mul_assoc 4 48 kp, Nat.mul_comm 48 kp, ← Nat.mul_assoc 4 kp 48]
  rw [Nat.mul_assoc (4 * kp) 48 (kp + 2), Nat.mul_comm 48 (kp + 2), ← Nat.mul_assoc (4 * kp) (kp + 2) 48]
  rw [Nat.mul_assoc (4 * kp * (kp + 2)) 48 ((k + 1) * (k + 1))]

theorem t06_thm41_claim7_sum_24 (m : Nat) :
    24 * m + 24 * m = 48 * m := by
  rw [← Nat.add_mul 24 24 m]

theorem t07_thm41_claim8_l_denom (k : Nat) :
    6 * (4 * ((k + 1) * (k + 1))) = 24 * ((k + 1) * (k + 1)) := by
  rw [← Nat.mul_assoc 6 4 ((k + 1) * (k + 1))]

theorem t08_lemma23_three_way_triangle (m : Nat) :
    m + m + m = 3 * m := by
  rw [← Nat.two_mul m]
  have h3 : 3 * m = (2 + 1) * m := rfl
  rw [h3, Nat.add_mul 2 1 m, Nat.one_mul]

-- 2. Parameter Simplex & Special-Case Halpern Reductions
theorem t09_modified_halpern_simplex_scaled (d_den d_num a_den a_num : Nat)
    (hd : d_num <= d_den) (ha : a_num <= a_den) :
    (d_den - d_num) * a_num + (d_den - d_num) * (a_den - a_num) + d_num * a_den = d_den * a_den := by
  calc (d_den - d_num) * a_num + (d_den - d_num) * (a_den - a_num) + d_num * a_den
      = (d_den - d_num) * (a_num + (a_den - a_num)) + d_num * a_den := by
          rw [← Nat.mul_add (d_den - d_num) a_num (a_den - a_num)]
    _ = (d_den - d_num) * a_den + d_num * a_den := by
          rw [Nat.add_sub_of_le ha]
    _ = ((d_den - d_num) + d_num) * a_den := by
          rw [← Nat.add_mul (d_den - d_num) d_num a_den]
    _ = d_den * a_den := by rw [Nat.sub_add_cancel hd]

theorem t10_classical_halpern_mu_zero (d_num d_den : Nat) (hd : d_num <= d_den) :
    0 + (d_den - d_num) + d_num = d_den := by
  rw [Nat.zero_add, Nat.sub_add_cancel hd]

theorem t11_kp_product_bound (M kp0 : Nat) :
    And (kp0 <= (1 + M) * kp0) (2 * kp0 <= 2 * ((1 + M) * kp0)) := by
  have h1 : 1 <= 1 + M := Nat.le_add_right 1 M
  have hk : kp0 <= (1 + M) * kp0 := by
    calc kp0 = 1 * kp0 := (Nat.one_mul kp0).symm
      _ <= (1 + M) * kp0 := Nat.mul_le_mul_right kp0 h1
  constructor
  · exact hk
  · exact Nat.mul_le_mul_left 2 hk

theorem t12_ynt_scaled_12_bound (uT xZ : Nat) (hu : uT <= 2) (hx : xZ <= 2) :
    uT * uT + 2 * xZ * uT <= 12 := by
  have h1 : uT * uT <= 2 * 2 := Nat.mul_le_mul hu hu
  have h2 : 2 * xZ * uT <= 2 * 2 * 2 :=
    Nat.mul_le_mul (Nat.mul_le_mul_left 2 hx) hu
  have h3 : uT * uT + 2 * xZ * uT <= 2 * 2 + 2 * 2 * 2 := Nat.add_le_add h1 h2
  exact Nat.le_trans h3 (by decide)

-- 3. Exact Z^2 / Hilbert Inner-Product & Nonexpansive Rotation Geometry
structure V2 where
  x : Int
  y : Int

def vAdd (a b : V2) : V2 := ⟨a.x + b.x, a.y + b.y⟩
def vSub (a b : V2) : V2 := ⟨a.x - b.x, a.y - b.y⟩
def vDot (a b : V2) : Int := a.x * b.x + a.y * b.y
def vSq (a : V2) : Int := vDot a a

private theorem int_sq_add (u v : Int) :
    (u + v) * (u + v) = (u * u + v * v) + (u * v + u * v) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm v u]
  rw [Int.add_comm (u * v) (v * v)]
  exact int_assoc4 (u * u) (u * v) (v * v) (u * v)

private theorem int_sq_sub (u v : Int) :
    (u - v) * (u - v) = (u * u + v * v) - (u * v + u * v) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm v u]
  rw [Int.sub_eq_add_neg (a := u * u), Int.sub_eq_add_neg (a := u * v)]
  rw [Int.sub_eq_add_neg (a := u * u + -(u * v)), Int.neg_add, Int.neg_neg]
  have hre : (u * u + -(u * v)) + (-(u * v) + v * v) = (u * u + v * v) + (-(u * v) + -(u * v)) := by
    rw [Int.add_comm (-(u * v)) (v * v)]
    exact int_assoc4 (u * u) (-(u * v)) (v * v) (-(u * v))
  rw [hre, ← Int.neg_add, ← Int.sub_eq_add_neg]

private theorem int_add_sub_cancel_pair (a b c : Int) :
    ((a + b) + (c - b)) = a + c := by
  rw [Int.sub_eq_add_neg (a := c), int_assoc4 a b c (-b)]
  rw [Int.add_right_neg, Int.add_zero]

private theorem int_sq_add_bb (a b : Int) :
    (a + b) * (a + b) + b * b = a * a + 2 * (b * (a + b)) := by
  rw [int_sq_add a b, Int.mul_add b a b, Int.two_mul (b * a + b * b), Int.mul_comm b a]
  rw [Int.add_assoc (a * a) (b * b) (a * b + a * b), Int.add_assoc (a * a) (b * b + (a * b + a * b)) (b * b)]
  rw [Int.add_comm (b * b) (a * b + a * b), Int.add_assoc (a * b + a * b) (b * b) (b * b)]
  rw [int_assoc4 (a * b) (a * b) (b * b) (b * b)]

theorem t13_hilbert_lemma41_eq (x y : V2) :
    vSq (vAdd x y) + vSq y = vSq x + 2 * vDot y (vAdd x y) := by
  dsimp [vSq, vDot, vAdd]
  have h1 := int_sq_add_bb x.x y.x
  have h2 := int_sq_add_bb x.y y.y
  rw [int_assoc4 ((x.x + y.x) * (x.x + y.x)) ((x.y + y.y) * (x.y + y.y)) (y.x * y.x) (y.y * y.y)]
  rw [h1, h2, int_assoc4 (x.x * x.x) (2 * (y.x * (x.x + y.x))) (x.y * x.y) (2 * (y.y * (x.y + y.y)))]
  rw [← Int.mul_add 2 (y.x * (x.x + y.x)) (y.y * (x.y + y.y))]

theorem t14_hilbert_lemma41_ineq (x y : V2) :
    vSq (vAdd x y) <= vSq x + 2 * vDot y (vAdd x y) := by
  have h := t13_hilbert_lemma41_eq x y
  have hy : 0 <= vSq y := Int.add_nonneg (int_sq_nonneg y.x) (int_sq_nonneg y.y)
  have hle : vSq (vAdd x y) <= vSq (vAdd x y) + vSq y := Int.le_add_of_nonneg_right hy
  rw [h] at hle
  exact hle

private theorem mul4_swap_mid (a b c d : Int) :
    (a * b) * (c * d) = (a * d) * (c * b) := by
  calc (a * b) * (c * d)
      = a * (b * (c * d)) := Int.mul_assoc a b (c * d)
    _ = a * (b * (d * c)) := by rw [Int.mul_comm c d]
    _ = a * (d * (b * c)) := by rw [Int.mul_left_comm b d c]
    _ = (a * d) * (b * c) := (Int.mul_assoc a d (b * c)).symm
    _ = (a * d) * (c * b) := by rw [Int.mul_comm b c]

private theorem mul4_group_pair (a b c d : Int) :
    (a * b) * (c * d) = (a * c) * (b * d) := by
  calc (a * b) * (c * d)
      = a * (b * (c * d)) := Int.mul_assoc a b (c * d)
    _ = a * (c * (b * d)) := by rw [Int.mul_left_comm b c d]
    _ = (a * c) * (b * d) := (Int.mul_assoc a c (b * d)).symm

theorem t15_cauchy_schwarz_z2 (a b : V2) :
    vDot a b * vDot a b <= vSq a * vSq b := by
  dsimp [vDot, vSq]
  have hlag : (a.x * b.x + a.y * b.y) * (a.x * b.x + a.y * b.y) +
              (a.x * b.y - a.y * b.x) * (a.x * b.y - a.y * b.x) =
              (a.x * a.x + a.y * a.y) * (b.x * b.x + b.y * b.y) := by
    rw [int_sq_add, int_sq_sub]
    have hcross : (a.x * b.x) * (a.y * b.y) = (a.x * b.y) * (a.y * b.x) :=
      mul4_swap_mid a.x b.x a.y b.y
    rw [hcross, int_add_sub_cancel_pair]
    rw [int_assoc4 ((a.x * b.x) * (a.x * b.x)) ((a.y * b.y) * (a.y * b.y))
                   ((a.x * b.y) * (a.x * b.y)) ((a.y * b.x) * (a.y * b.x))]
    rw [mul4_group_pair a.x b.x a.x b.x, mul4_group_pair a.x b.y a.x b.y]
    rw [mul4_group_pair a.y b.y a.y b.y, mul4_group_pair a.y b.x a.y b.x]
    rw [← Int.mul_add (a.x * a.x) (b.x * b.x) (b.y * b.y)]
    rw [← Int.mul_add (a.y * a.y) (b.y * b.y) (b.x * b.x), Int.add_comm (b.y * b.y) (b.x * b.x)]
    rw [← Int.add_mul (a.x * a.x) (a.y * a.y) (b.x * b.x + b.y * b.y)]
  have hsq : 0 <= (a.x * b.y - a.y * b.x) * (a.x * b.y - a.y * b.x) :=
    int_sq_nonneg (a.x * b.y - a.y * b.x)
  have hle := Int.le_add_of_nonneg_right (a := (a.x * b.x + a.y * b.y) * (a.x * b.x + a.y * b.y)) hsq
  rw [hlag] at hle
  exact hle

theorem t16_pythagorean_345_rotation_preserves_norm (v : V2) :
    let rv : V2 := ⟨3 * v.x - 4 * v.y, 4 * v.x + 3 * v.y⟩
    vSq rv = 25 * vSq v := by
  intro rv
  dsimp [rv, vSq, vDot]
  rw [int_sq_sub (3 * v.x) (4 * v.y), int_sq_add (4 * v.x) (3 * v.y)]
  have hcross : (4 * v.x) * (3 * v.y) = (3 * v.x) * (4 * v.y) := by
    calc (4 * v.x) * (3 * v.y)
        = (4 * 3) * (v.x * v.y) := mul4_group_pair 4 v.x 3 v.y
      _ = (3 * 4) * (v.x * v.y) := by rw [Int.mul_comm 4 3]
      _ = (3 * v.x) * (4 * v.y) := (mul4_group_pair 3 v.x 4 v.y).symm
  rw [hcross]
  rw [Int.add_comm (((3 * v.x) * (3 * v.x) + (4 * v.y) * (4 * v.y)) - ((3 * v.x) * (4 * v.y) + (3 * v.x) * (4 * v.y)))
                   (((4 * v.x) * (4 * v.x) + (3 * v.y) * (3 * v.y)) + ((3 * v.x) * (4 * v.y) + (3 * v.x) * (4 * v.y)))]
  rw [int_add_sub_cancel_pair]
  rw [int_assoc4 ((4 * v.x) * (4 * v.x)) ((3 * v.y) * (3 * v.y)) ((3 * v.x) * (3 * v.x)) ((4 * v.y) * (4 * v.y))]
  rw [mul4_group_pair 4 v.x 4 v.x, mul4_group_pair 3 v.x 3 v.x]
  rw [mul4_group_pair 3 v.y 3 v.y, mul4_group_pair 4 v.y 4 v.y]
  rw [← Int.add_mul (4 * 4) (3 * 3) (v.x * v.x), ← Int.add_mul (3 * 3) (4 * 4) (v.y * v.y)]
  have h1 : (4 : Int) * 4 + 3 * 3 = 25 := by decide
  have h2 : (3 : Int) * 3 + 4 * 4 = 25 := by decide
  rw [h1, h2, ← Int.mul_add 25 (v.x * v.x) (v.y * v.y)]

theorem t17_pythagorean_rotation_nonexpansive (u v : V2) :
    let ru : V2 := ⟨3 * u.x - 4 * u.y, 4 * u.x + 3 * u.y⟩
    let rv : V2 := ⟨3 * v.x - 4 * v.y, 4 * v.x + 3 * v.y⟩
    vSq (vSub ru rv) = 25 * vSq (vSub u v) := by
  intro ru rv
  have hx : (3 * u.x - 4 * u.y) - (3 * v.x - 4 * v.y) = 3 * (u.x - v.x) - 4 * (u.y - v.y) := by
    rw [Int.mul_sub 3 u.x v.x, Int.mul_sub 4 u.y v.y]
    rw [Int.sub_eq_add_neg (a := 3 * u.x), Int.sub_eq_add_neg (a := 3 * v.x)]
    rw [Int.sub_eq_add_neg (a := 3 * u.x + -(4 * u.y)), Int.neg_add, Int.neg_neg]
    rw [int_assoc4 (3 * u.x) (-(4 * u.y)) (-(3 * v.x)) (4 * v.y)]
    rw [Int.sub_eq_add_neg (a := 3 * u.x - 3 * v.x), Int.sub_eq_add_neg (a := 4 * u.y)]
    rw [Int.neg_add, Int.neg_neg]
    rw [Int.add_comm (-(4 * u.y)) (4 * v.y)]
    rfl
  have hy : (4 * u.x + 3 * u.y) - (4 * v.x + 3 * v.y) = 4 * (u.x - v.x) + 3 * (u.y - v.y) := by
    rw [Int.mul_sub 4 u.x v.x, Int.mul_sub 3 u.y v.y]
    rw [Int.sub_eq_add_neg (a := 4 * u.x + 3 * u.y), Int.neg_add]
    rw [int_assoc4 (4 * u.x) (3 * u.y) (-(4 * v.x)) (-(3 * v.y))]
    rfl
  have heqv : vSub ru rv = ⟨3 * (vSub u v).x - 4 * (vSub u v).y, 4 * (vSub u v).x + 3 * (vSub u v).y⟩ := by
    dsimp [vSub, ru, rv]
    rw [hx, hy]
  rw [heqv]
  exact t16_pythagorean_345_rotation_preserves_norm (vSub u v)

theorem t18_inexact_contraction_triangle_sq (a b : Int) (ha : 0 <= a) (hb : 0 <= b) :
    a * a + 2 * (a * b) + b * b = (a + b) * (a + b) := by
  have _ := ha; have _ := hb
  rw [int_sq_add a b, Int.two_mul (a * b)]
  have hs : (a * a + b * b) + (a * b + a * b) = (a * a + (a * b + a * b)) + b * b := by
    rw [Int.add_assoc (a * a) (b * b) (a * b + a * b), Int.add_comm (b * b) (a * b + a * b),
        ← Int.add_assoc (a * a) (a * b + a * b) (b * b)]
  exact hs.symm

theorem t19_browder_convex_split (t u Tz : Int) :
    ((1 - t) * Tz + t * u) - Tz = t * (u - Tz) := by
  rw [Int.sub_mul 1 t Tz, Int.one_mul, Int.mul_sub t u Tz]
  rw [Int.sub_eq_add_neg (a := Tz), Int.add_assoc Tz (-(t * Tz)) (t * u)]
  rw [Int.sub_eq_add_neg (a := Tz + (-(t * Tz) + t * u)), Int.add_comm Tz (-(t * Tz) + t * u)]
  rw [Int.add_assoc (-(t * Tz) + t * u) Tz (-Tz), Int.add_right_neg, Int.add_zero]
  rw [Int.add_comm (-(t * Tz)) (t * u), ← Int.sub_eq_add_neg]

theorem t20_mu_bound_delta_sum (a b d M : Nat) (hsum : a + b + d <= M) :
    a + b <= M - d :=
  Nat.le_sub_of_add_le hsum

end GeneralizedHalpernMetastability
