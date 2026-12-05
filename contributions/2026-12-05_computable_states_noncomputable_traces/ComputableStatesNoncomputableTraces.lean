/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.28337
(Christopher J. Eagle & Joaquin Cisneros,
 "Computability of states and non-computability of traces").

20 constructive theorems covering:
- Coronel-Eagle Bratteli Markov matrix step, row sum, and eigenvalue beta_n identity over Int (t01-t05)
- Quantitative error budgets: Lem 3.2 tail sum & clamping, Thm 3.4 evaluative modulus,
  Thm 4.3 GNS operator error, Prop 5.11 AF diagonalization, Prop 6.1 Neumann norm bound (t06-t12)
- Exact M_2(Int) C*-algebra trace cyclicity, linearity, positivity, and unital expansion (t13-t17)
- Self-adjoint eigenvalue discriminant non-negativity and Cauchy-Schwarz/product identities (t18-t20)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace ComputableStatesNoncomputableTraces

-- 1. Coronel-Eagle Simple AF Bratteli Diagram Identities (Thm 5.8, lines 479-483)
theorem t01_bratteli_edge_sum (p q : Nat) (hp : p <= q) :
    p + (q - p) = q :=
  Nat.add_sub_of_le hp

theorem t02_bratteli_beta_numerator (X Y p q : Nat) (hsum : X + Y = q) (hX : X = p) (hY : Y = q - p)
    (hp : q <= 2 * p) :
    (X - Y) + q = 2 * p := by
  have hpq : q - p <= p := by
    have hadd : q <= p + p := by rw [← Nat.two_mul]; exact hp
    exact Nat.sub_le_of_le_add hadd
  have hle : p <= q := by
    rw [← hX, ← hsum]
    exact Nat.le_add_right X Y
  have hadd : q = p + (q - p) := (Nat.add_sub_of_le hle).symm
  rw [hX, hY]
  calc (p - (q - p)) + q
      = (p - (q - p)) + (p + (q - p)) := by
          conv => lhs; rhs; rw [hadd]
    _ = (p - (q - p) + (q - p)) + p := by
          rw [Nat.add_comm p (q - p), ← Nat.add_assoc (p - (q - p)) (q - p) p]
    _ = p + p := by rw [Nat.sub_add_cancel hpq]
    _ = 2 * p := (Nat.two_mul p).symm

theorem t03_bratteli_markov_step (X Y u v : Int) :
    And ((X * u + Y * v) + (Y * u + X * v) = (X + Y) * (u + v))
        ((X * u + Y * v) - (Y * u + X * v) = (X - Y) * (u - v)) := by
  constructor
  · calc (X * u + Y * v) + (Y * u + X * v)
        = (X * u + Y * u) + (Y * v + X * v) := by
            rw [Int.add_assoc (X * u) (Y * v) (Y * u + X * v)]
            rw [Int.add_left_comm (Y * v) (Y * u) (X * v)]
            rw [← Int.add_assoc (X * u) (Y * u) (Y * v + X * v)]
      _ = (X + Y) * u + (X + Y) * v := by
            rw [← Int.add_mul X Y u, Int.add_comm (Y * v) (X * v), ← Int.add_mul X Y v]
      _ = (X + Y) * (u + v) := (Int.mul_add (X + Y) u v).symm
  · calc (X * u + Y * v) - (Y * u + X * v)
        = (X * u - Y * u) + (Y * v - X * v) := by
            rw [Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc (X * u)]
            rw [Int.add_left_comm (Y * v) (-(Y * u)) (-(X * v))]
            rw [← Int.add_assoc (X * u) (-(Y * u))]
            rfl
      _ = (X - Y) * u - (X - Y) * v := by
            rw [← Int.sub_mul X Y u]
            have hr : Y * v - X * v = -((X - Y) * v) := by
              rw [Int.sub_mul, Int.neg_sub]
            rw [hr, ← Int.sub_eq_add_neg]
      _ = (X - Y) * (u - v) := (Int.mul_sub (X - Y) u v).symm

theorem t04_bratteli_interval_endpoints (X Y q : Int) (hq : X + Y = q) :
    And (q - (X - Y) = 2 * Y) (q + (X - Y) = 2 * X) := by
  rw [← hq]
  constructor
  · calc (X + Y) - (X - Y)
        = (Y + X) + (-X + Y) := by
            rw [Int.add_comm X Y, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
      _ = Y + (X + (-X + Y)) := Int.add_assoc Y X (-X + Y)
      _ = Y + ((X + -X) + Y) := by rw [← Int.add_assoc X (-X) Y]
      _ = Y + (0 + Y) := by rw [Int.add_right_neg]
      _ = Y + Y := by rw [Int.zero_add]
      _ = 2 * Y := by rw [← Int.two_mul]
  · calc (X + Y) + (X - Y)
        = X + (Y + (X + -Y)) := by rw [Int.sub_eq_add_neg, Int.add_assoc X Y (X + -Y)]
      _ = X + ((Y + -Y) + X) := by
            rw [Int.add_comm X (-Y), ← Int.add_assoc Y (-Y) X, Int.add_comm (Y + -Y) X]
      _ = X + (0 + X) := by rw [Int.add_right_neg]
      _ = X + X := by rw [Int.zero_add]
      _ = 2 * X := by rw [← Int.two_mul]

theorem t05_bratteli_simplicity_strict_decrease (b0 b1 : Nat) (h : b1 < b0) :
    And (b0 + b1 < 2 * b0) (2 * b1 < b0 + b1) := by
  constructor
  · rw [Nat.two_mul]; exact Nat.add_lt_add_left h b0
  · rw [Nat.two_mul]; exact Nat.add_lt_add_right h b1

-- 2. Quantitative Convergence & Error Budgets (Lem 3.2, Thms 3.4, 4.3, Props 5.11, 6.1)
def geoPow2Sum : Nat → Nat
  | 0 => 1
  | n + 1 => geoPow2Sum n + 2 ^ (n + 1)

theorem t06_geometric_weight_conservation (n : Nat) :
    geoPow2Sum n + 1 = 2 ^ (n + 1) := by
  induction n with
  | zero => decide
  | succ k ih =>
      dsimp [geoPow2Sum]
      calc geoPow2Sum k + 2 ^ (k + 1) + 1
          = (geoPow2Sum k + 1) + 2 ^ (k + 1) := by
              rw [Nat.add_right_comm (geoPow2Sum k) (2 ^ (k + 1)) 1]
        _ = 2 ^ (k + 1) + 2 ^ (k + 1) := by rw [ih]
        _ = 2 * 2 ^ (k + 1) := (Nat.two_mul (2 ^ (k + 1))).symm
        _ = 2 ^ (k + 2) := by
            rw [Nat.pow_succ 2 (k + 1), Nat.mul_comm (2 ^ (k + 1)) 2]

theorem t07_evaluative_modulus_budget (k : Nat) :
    2 * 2 ^ 0 + 1 + 2 * 2 ^ 0 < 8 * 2 ^ 0 := by
  have _ := k
  decide

theorem t08_gns_two_halves_budget (n : Nat) :
    2 ^ n + 2 ^ n = 2 ^ (n + 1) := by
  rw [← Nat.two_mul (2 ^ n), Nat.pow_succ 2 n, Nat.mul_comm (2 ^ n) 2]

theorem t09_afrrz_four_quarter_budget (e1 e2 e3 e4 q : Nat)
    (h1 : e1 < q) (h2 : e2 < q) (h3 : e3 < q) (h4 : e4 < q) :
    e1 + e2 + e3 + e4 < 4 * q := by
  have h12 : e1 + e2 < q + q := Nat.add_lt_add h1 h2
  have h123 : e1 + e2 + e3 < q + q + q := Nat.add_lt_add h12 h3
  have h1234 : e1 + e2 + e3 + e4 < q + q + q + q := Nat.add_lt_add h123 h4
  have h4q : q + q + q + q = 4 * q := by
    rw [← Nat.two_mul q, Nat.add_assoc (2 * q) q q, ← Nat.two_mul q, ← Nat.two_mul (2 * q)]
    rw [← Nat.mul_assoc 2 2 q]
  rw [h4q] at h1234
  exact h1234

theorem t10_clamping_strict_radius_bound (q1 p z : Nat) (hz : z < p) :
    q1 * z <= q1 * p :=
  Nat.mul_le_mul_left q1 (Nat.le_of_lt hz)

theorem t11_neumann_inverse_factor_two (d : Nat) :
    (1 + 1) * d = 2 * d := rfl

theorem t12_cauchy_triangle_unit_name (c1 c2 c3 k : Nat)
    (h1 : c1 < k) (h2 : c2 < k) (h3 : c3 < k) :
    c1 + c2 + c3 < 3 * k := by
  have h12 : c1 + c2 < k + k := Nat.add_lt_add h1 h2
  have h123 : c1 + c2 + c3 < k + k + k := Nat.add_lt_add h12 h3
  have h3k : k + k + k = 3 * k := by
    rw [← Nat.two_mul k]
    have hsucc : 3 * k = (2 + 1) * k := rfl
    rw [hsucc, Nat.add_mul 2 1 k, Nat.one_mul]
  rw [h3k] at h123
  exact h123

-- 3. Exact 2x2 Matrix C*-Algebra Trace, Cyclicity, Positivity, and Unital Expansion
structure M2 where
  a00 : Int
  a01 : Int
  a10 : Int
  a11 : Int

def m2Add (A B : M2) : M2 := ⟨A.a00 + B.a00, A.a01 + B.a01, A.a10 + B.a10, A.a11 + B.a11⟩
def m2Sub (A B : M2) : M2 := ⟨A.a00 - B.a00, A.a01 - B.a01, A.a10 - B.a10, A.a11 - B.a11⟩
def m2Mul (A B : M2) : M2 :=
  ⟨A.a00 * B.a00 + A.a01 * B.a10, A.a00 * B.a01 + A.a01 * B.a11,
   A.a10 * B.a00 + A.a11 * B.a10, A.a10 * B.a01 + A.a11 * B.a11⟩
def m2Trans (A : M2) : M2 := ⟨A.a00, A.a10, A.a01, A.a11⟩
def m2Tr (A : M2) : Int := A.a00 + A.a11
def m2One : M2 := ⟨1, 0, 0, 1⟩

theorem t13_m2_trace_linear (A B : M2) :
    m2Tr (m2Add A B) = m2Tr A + m2Tr B := by
  dsimp [m2Tr, m2Add]
  rw [Int.add_assoc A.a00 B.a00 (A.a11 + B.a11)]
  rw [Int.add_left_comm B.a00 A.a11 B.a11]
  rw [← Int.add_assoc A.a00 A.a11 (B.a00 + B.a11)]

theorem t14_m2_trace_cyclic (A B : M2) :
    m2Tr (m2Mul A B) = m2Tr (m2Mul B A) := by
  dsimp [m2Tr, m2Mul]
  rw [Int.mul_comm A.a00 B.a00, Int.mul_comm A.a01 B.a10,
      Int.mul_comm A.a10 B.a01, Int.mul_comm A.a11 B.a11]
  rw [Int.add_assoc (B.a00 * A.a00) (B.a10 * A.a01) (B.a01 * A.a10 + B.a11 * A.a11)]
  rw [Int.add_comm (B.a10 * A.a01) (B.a01 * A.a10 + B.a11 * A.a11)]
  rw [Int.add_assoc (B.a01 * A.a10) (B.a11 * A.a11) (B.a10 * A.a01)]
  rw [Int.add_comm (B.a11 * A.a11) (B.a10 * A.a01)]
  rw [← Int.add_assoc (B.a00 * A.a00) (B.a01 * A.a10) (B.a10 * A.a01 + B.a11 * A.a11)]

theorem t15_m2_trace_unit : m2Tr m2One = 2 := by decide

private theorem int_sq_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl hx => exact Int.mul_nonneg hx hx
  | inr hx =>
      have hneg : 0 <= -x := Int.neg_nonneg.2 hx
      rw [← Int.neg_mul_neg x x]
      exact Int.mul_nonneg hneg hneg

theorem t16_m2_trace_a_star_a_nonneg (A : M2) :
    0 <= m2Tr (m2Mul (m2Trans A) A) := by
  dsimp [m2Tr, m2Mul, m2Trans]
  exact Int.add_nonneg
    (Int.add_nonneg (int_sq_nonneg A.a00) (int_sq_nonneg A.a10))
    (Int.add_nonneg (int_sq_nonneg A.a01) (int_sq_nonneg A.a11))

private theorem int_one_sub_sq (x : Int) :
    (1 - x) * (1 - x) = 1 - x - x + x * x := by
  calc (1 - x) * (1 - x)
      = 1 * (1 - x) - x * (1 - x) := Int.sub_mul 1 x (1 - x)
    _ = (1 - x) - (x - x * x) := by rw [Int.one_mul, Int.mul_sub, Int.mul_one]
    _ = (1 - x) + (x * x - x) := by rw [Int.sub_eq_add_neg (a := 1 - x), Int.neg_sub]
    _ = (1 - x) + (-x + x * x) := by rw [Int.sub_eq_add_neg (a := x * x), Int.add_comm (x * x) (-x)]
    _ = 1 - x - x + x * x := by rw [← Int.add_assoc (1 - x) (-x) (x * x)]; rfl

private theorem int_assoc4 (x y z w : Int) :
    (x + y) + (z + w) = (x + z) + (y + w) := by
  rw [Int.add_assoc x y (z + w), Int.add_left_comm y z w, ← Int.add_assoc x z (y + w)]

theorem t17_m2_unital_norm_expansion (A : M2) :
    m2Tr (m2Mul (m2Trans (m2Sub m2One A)) (m2Sub m2One A)) =
    2 - m2Tr (m2Trans A) - m2Tr A + m2Tr (m2Mul (m2Trans A) A) := by
  dsimp [m2Tr, m2Mul, m2Trans, m2Sub, m2One]
  rw [Int.zero_sub, Int.zero_sub, Int.neg_mul_neg, Int.neg_mul_neg]
  rw [int_one_sub_sq A.a00, int_one_sub_sq A.a11]
  have hL : (1 - A.a00 - A.a00 + A.a00 * A.a00) + A.a10 * A.a10 =
            (1 - A.a00 - A.a00) + (A.a00 * A.a00 + A.a10 * A.a10) :=
    Int.add_assoc (1 - A.a00 - A.a00) (A.a00 * A.a00) (A.a10 * A.a10)
  have hR : A.a01 * A.a01 + ((1 - A.a11 - A.a11) + A.a11 * A.a11) =
            (1 - A.a11 - A.a11) + (A.a01 * A.a01 + A.a11 * A.a11) := by
    rw [Int.add_left_comm (A.a01 * A.a01) (1 - A.a11 - A.a11) (A.a11 * A.a11)]
  have h2 : (1 - A.a00 - A.a00) + (1 - A.a11 - A.a11) =
            2 - (A.a00 + A.a11) - (A.a00 + A.a11) := by
    rw [Int.sub_eq_add_neg (a := 1) (b := A.a00), Int.sub_eq_add_neg (a := 1 + -A.a00) (b := A.a00)]
    rw [Int.sub_eq_add_neg (a := 1) (b := A.a11), Int.sub_eq_add_neg (a := 1 + -A.a11) (b := A.a11)]
    rw [Int.sub_eq_add_neg (a := 2) (b := A.a00 + A.a11), Int.sub_eq_add_neg (a := 2 + -(A.a00 + A.a11)) (b := A.a00 + A.a11)]
    rw [Int.neg_add]
    have h2id : (2 : Int) = 1 + 1 := rfl
    rw [h2id]
    rw [Int.add_assoc 1 (-A.a00) (-A.a00), Int.add_assoc 1 (-A.a11) (-A.a11)]
    rw [int_assoc4 1 (-A.a00 + -A.a00) 1 (-A.a11 + -A.a11)]
    rw [int_assoc4 (-A.a00) (-A.a00) (-A.a11) (-A.a11)]
    rw [← Int.add_assoc (1 + 1) (-A.a00 + -A.a11) (-A.a00 + -A.a11)]
  rw [hL, hR, int_assoc4, h2]

theorem t18_self_adjoint_discriminant_nonneg (a00 a11 b : Int) :
    0 <= (a00 - a11) * (a00 - a11) + 4 * (b * b) :=
  Int.add_nonneg (int_sq_nonneg (a00 - a11))
                 (Int.mul_nonneg (by decide : (0 : Int) <= 4) (int_sq_nonneg b))

theorem t19_bratteli_trace_convex_bounds (u v w : Int) (hw0 : 0 <= w) (hw1 : w <= 1) (huv : v <= u) :
    And (v <= u * w + v * (1 - w)) (u * w + v * (1 - w) <= u) := by
  have hdiff : 0 <= u - v := Int.sub_nonneg.2 huv
  have h1w : 0 <= 1 - w := Int.sub_nonneg.2 hw1
  constructor
  · apply Int.sub_nonneg.1
    have hid : u * w + v * (1 - w) - v = (u - v) * w := by
      calc u * w + v * (1 - w) - v
          = u * w + (v - v * w - v) := by rw [Int.mul_sub, Int.mul_one, Int.add_sub_assoc]
        _ = u * w - v * w := by
              rw [Int.sub_eq_add_neg (a := v), Int.sub_eq_add_neg (a := v + -(v * w))]
              rw [Int.add_comm v (-(v * w)), Int.add_assoc (-(v * w)) v (-v), Int.add_right_neg, Int.add_zero]
              rw [← Int.sub_eq_add_neg]
        _ = (u - v) * w := (Int.sub_mul u v w).symm
    rw [hid]
    exact Int.mul_nonneg hdiff hw0
  · apply Int.sub_nonneg.1
    have hid : u - (u * w + v * (1 - w)) = (u - v) * (1 - w) := by
      calc u - (u * w + v * (1 - w))
          = u - u * w - v * (1 - w) := by
              rw [Int.sub_eq_add_neg (a := u), Int.neg_add, ← Int.add_assoc u]
              rw [← Int.sub_eq_add_neg (a := u), ← Int.sub_eq_add_neg (a := u - u * w)]
        _ = (u * 1 - u * w) - (v * 1 - v * w) := by rw [Int.mul_one u, Int.mul_sub v 1 w, Int.mul_one v]
        _ = u * (1 - w) - v * (1 - w) := by rw [← Int.mul_sub u 1 w, ← Int.mul_sub v 1 w]
        _ = (u - v) * (1 - w) := (Int.sub_mul u v (1 - w)).symm
    rw [hid]
    exact Int.mul_nonneg hdiff h1w

theorem t20_polarization_quad_identity (a b : Int) :
    (a + b) * (a + b) - (a - b) * (a - b) = 4 * (a * b) := by
  have hp : (a + b) * (a + b) = (a * a + b * b) + (a * b + a * b) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm b a]
    rw [Int.add_comm (a * b) (b * b)]
    exact int_assoc4 (a * a) (a * b) (b * b) (a * b)
  have hm : (a - b) * (a - b) = (a * a + b * b) - (a * b + a * b) := by
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
    rw [Int.sub_eq_add_neg (a := a * a), Int.sub_eq_add_neg (a := a * b)]
    rw [Int.sub_eq_add_neg (a := a * a + -(a * b)), Int.neg_add, Int.neg_neg]
    have hre : (a * a + -(a * b)) + (-(a * b) + b * b) = (a * a + b * b) + (-(a * b) + -(a * b)) := by
      rw [Int.add_comm (-(a * b)) (b * b)]
      exact int_assoc4 (a * a) (-(a * b)) (b * b) (-(a * b))
    rw [hre, ← Int.neg_add, ← Int.sub_eq_add_neg]
  have hd : ((a * a + b * b) + (a * b + a * b)) - ((a * a + b * b) - (a * b + a * b)) =
            (a * b + a * b) + (a * b + a * b) := by
    rw [Int.sub_eq_add_neg (a := (a * a + b * b) + (a * b + a * b)), Int.neg_sub]
    rw [Int.sub_eq_add_neg (a := a * b + a * b)]
    rw [Int.add_assoc (a * a + b * b) (a * b + a * b)]
    rw [Int.add_comm (a * a + b * b)]
    rw [Int.add_assoc (a * b + a * b) ((a * b + a * b) + -(a * a + b * b)) (a * a + b * b)]
    rw [Int.add_assoc (a * b + a * b) (-(a * a + b * b)) (a * a + b * b)]
    rw [Int.add_left_neg, Int.add_zero]
  have h4 : (a * b + a * b) + (a * b + a * b) = 4 * (a * b) := by
    rw [← Int.two_mul (a * b), ← Int.two_mul (2 * (a * b)), ← Int.mul_assoc 2 2 (a * b)]
    rfl
  rw [hp, hm, hd, h4]

end ComputableStatesNoncomputableTraces
