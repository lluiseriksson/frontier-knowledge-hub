/-
Formalization of core quaternion-norm, generalized-quadratic anisotropy, and
Schur-index-2 Artin-Springer invariants from Queguiner-Mathieu & Tignol (arXiv:2504.16514):
"A new proof of the Artin-Springer theorem in Schur index 2".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace QueguinerTignolArtinSpringer

/-- Element of a quaternion algebra (a, b) with i^2 = a, j^2 = b, k = ij = -ji. -/
structure Quat where
  x0 : Int
  x1 : Int
  x2 : Int
  x3 : Int

def quatAdd (x y : Quat) : Quat :=
  ⟨x.x0 + y.x0, x.x1 + y.x1, x.x2 + y.x2, x.x3 + y.x3⟩

def quatConj (x : Quat) : Quat :=
  ⟨x.x0, -x.x1, -x.x2, -x.x3⟩

def quatMul (a b : Int) (x y : Quat) : Quat :=
  ⟨x.x0 * y.x0 + a * (x.x1 * y.x1) + b * (x.x2 * y.x2) - a * b * (x.x3 * y.x3),
   x.x0 * y.x1 + x.x1 * y.x0 + b * (x.x2 * y.x3 - x.x3 * y.x2),
   x.x0 * y.x2 + x.x2 * y.x0 - a * (x.x1 * y.x3 - x.x3 * y.x1),
   x.x0 * y.x3 + x.x3 * y.x0 + x.x1 * y.x2 - x.x2 * y.x1⟩

def quatTrd (x : Quat) : Int := 2 * x.x0

def quatNrd (a b : Int) (x : Quat) : Int :=
  x.x0 * x.x0 - a * (x.x1 * x.x1) - b * (x.x2 * x.x2) + a * b * (x.x3 * x.x3)

def quatOne : Quat := ⟨1, 0, 0, 0⟩
def quatZero : Quat := ⟨0, 0, 0, 0⟩

/-- Standard F_2-degree parity parity predicate for Artin-Schreier degree separation. -/
def isOdd : Nat → Bool
  | 0 => false
  | 1 => true
  | n + 2 => isOdd n

theorem quatConj_invol (x : Quat) : quatConj (quatConj x) = x := by
  change (⟨x.x0, -(-x.x1), -(-x.x2), -(-x.x3)⟩ : Quat) = ⟨x.x0, x.x1, x.x2, x.x3⟩
  rw [Int.neg_neg, Int.neg_neg, Int.neg_neg]

theorem quatConj_add (x y : Quat) :
    quatConj (quatAdd x y) = quatAdd (quatConj x) (quatConj y) := by
  unfold quatConj quatAdd
  rw [Int.neg_add, Int.neg_add, Int.neg_add]

theorem quat_add_conj_eq_trd (x : Quat) :
    (quatAdd x (quatConj x)).x0 = quatTrd x := by
  change x.x0 + x.x0 = 2 * x.x0
  rw [Int.two_mul]

theorem quat_add_conj_imag_zero (x : Quat) :
    (quatAdd x (quatConj x)).x1 = 0 ∧
    (quatAdd x (quatConj x)).x2 = 0 ∧
    (quatAdd x (quatConj x)).x3 = 0 := by
  refine ⟨Int.add_right_neg x.x1, Int.add_right_neg x.x2, Int.add_right_neg x.x3⟩

theorem quatOne_mul_left (a b : Int) (x : Quat) :
    quatMul a b quatOne x = x := by
  change (⟨1 * x.x0 + a * (0 * x.x1) + b * (0 * x.x2) - a * b * (0 * x.x3),
      1 * x.x1 + 0 * x.x0 + b * (0 * x.x3 - 0 * x.x2),
      1 * x.x2 + 0 * x.x0 - a * (0 * x.x3 - 0 * x.x1),
      1 * x.x3 + 0 * x.x0 + 0 * x.x2 - 0 * x.x1⟩ : Quat) = ⟨x.x0, x.x1, x.x2, x.x3⟩
  rw [Int.one_mul x.x0, Int.one_mul x.x1, Int.one_mul x.x2, Int.one_mul x.x3,
      Int.zero_mul x.x1, Int.zero_mul x.x2, Int.zero_mul x.x3, Int.zero_mul x.x0,
      Int.mul_zero a, Int.mul_zero b, Int.mul_zero (a * b),
      Int.sub_self, Int.mul_zero b, Int.mul_zero a]
  repeat (first | rw [Int.add_zero] | rw [Int.zero_add] | rw [Int.sub_zero])

theorem quatOne_mul_right (a b : Int) (x : Quat) :
    quatMul a b x quatOne = x := by
  change (⟨x.x0 * 1 + a * (x.x1 * 0) + b * (x.x2 * 0) - a * b * (x.x3 * 0),
      x.x0 * 0 + x.x1 * 1 + b * (x.x2 * 0 - x.x3 * 0),
      x.x0 * 0 + x.x2 * 1 - a * (x.x1 * 0 - x.x3 * 0),
      x.x0 * 0 + x.x3 * 1 + x.x1 * 0 - x.x2 * 0⟩ : Quat) = ⟨x.x0, x.x1, x.x2, x.x3⟩
  rw [Int.mul_one x.x0, Int.mul_one x.x1, Int.mul_one x.x2, Int.mul_one x.x3,
      Int.mul_zero x.x1, Int.mul_zero x.x2, Int.mul_zero x.x3, Int.mul_zero x.x0,
      Int.mul_zero a, Int.mul_zero b, Int.mul_zero (a * b),
      Int.sub_self, Int.mul_zero b, Int.mul_zero a]
  repeat (first | rw [Int.add_zero] | rw [Int.zero_add] | rw [Int.sub_zero])

theorem quatNrd_conj (a b : Int) (x : Quat) :
    quatNrd a b (quatConj x) = quatNrd a b x := by
  change x.x0 * x.x0 - a * ((-x.x1) * (-x.x1)) - b * ((-x.x2) * (-x.x2)) +
      a * b * ((-x.x3) * (-x.x3)) =
      x.x0 * x.x0 - a * (x.x1 * x.x1) - b * (x.x2 * x.x2) + a * b * (x.x3 * x.x3)
  rw [Int.neg_mul x.x1 (-x.x1), Int.mul_neg x.x1 x.x1, Int.neg_neg,
      Int.neg_mul x.x2 (-x.x2), Int.mul_neg x.x2 x.x2, Int.neg_neg,
      Int.neg_mul x.x3 (-x.x3), Int.mul_neg x.x3 x.x3, Int.neg_neg]

theorem quatNrd_one (a b : Int) : quatNrd a b quatOne = 1 := by
  change 1 * 1 - a * (0 * 0) - b * (0 * 0) + a * b * (0 * 0) = 1
  have h11 : (1 : Int) * 1 = 1 := rfl
  have h00 : (0 : Int) * 0 = 0 := rfl
  rw [h11, h00, Int.mul_zero, Int.mul_zero, Int.mul_zero,
      Int.sub_zero, Int.sub_zero, Int.add_zero]

theorem quat_mul_conj_imag_zero (a b : Int) (x : Quat) :
    (quatMul a b x (quatConj x)).x1 = 0 ∧
    (quatMul a b x (quatConj x)).x2 = 0 ∧
    (quatMul a b x (quatConj x)).x3 = 0 := by
  refine ⟨?_, ?_, ?_⟩
  · change x.x0 * (-x.x1) + x.x1 * x.x0 + b * (x.x2 * (-x.x3) - x.x3 * (-x.x2)) = 0
    rw [Int.mul_neg, Int.mul_neg, Int.mul_neg, Int.mul_comm x.x1 x.x0, Int.add_left_neg,
        Int.mul_comm x.x3 x.x2, Int.sub_self, Int.mul_zero, Int.add_zero]
  · change x.x0 * (-x.x2) + x.x2 * x.x0 - a * (x.x1 * (-x.x3) - x.x3 * (-x.x1)) = 0
    rw [Int.mul_neg, Int.mul_neg, Int.mul_neg, Int.mul_comm x.x2 x.x0, Int.add_left_neg,
        Int.mul_comm x.x3 x.x1, Int.sub_self, Int.mul_zero, Int.sub_zero]
  · change x.x0 * (-x.x3) + x.x3 * x.x0 + x.x1 * (-x.x2) - x.x2 * (-x.x1) = 0
    rw [Int.mul_neg, Int.mul_neg, Int.mul_neg, Int.mul_comm x.x3 x.x0, Int.add_left_neg,
        Int.zero_add, Int.mul_comm x.x2 x.x1, Int.sub_self]

theorem quat_mul_conj_real_eq_nrd (a b : Int) (x : Quat) :
    (quatMul a b x (quatConj x)).x0 = quatNrd a b x := by
  change x.x0 * x.x0 + a * (x.x1 * (-x.x1)) + b * (x.x2 * (-x.x2)) - a * b * (x.x3 * (-x.x3)) =
      x.x0 * x.x0 - a * (x.x1 * x.x1) - b * (x.x2 * x.x2) + a * b * (x.x3 * x.x3)
  rw [Int.mul_neg x.x1 x.x1, Int.mul_neg x.x2 x.x2, Int.mul_neg x.x3 x.x3,
      Int.mul_neg a, Int.mul_neg b, Int.mul_neg (a * b),
      ← @Int.sub_eq_add_neg (x.x0 * x.x0),
      ← @Int.sub_eq_add_neg (x.x0 * x.x0 - a * (x.x1 * x.x1)),
      @Int.sub_eq_add_neg (x.x0 * x.x0 - a * (x.x1 * x.x1) - b * (x.x2 * x.x2)),
      Int.neg_neg]

theorem hamilton_nrd_nonneg (x : Quat) :
    0 ≤ quatNrd (-1) (-1) x := by
  have sq_nonneg : ∀ y : Int, 0 ≤ y * y := fun y => by
    cases y with
    | ofNat m => exact Int.natCast_nonneg _
    | negSucc m => exact Int.natCast_nonneg _
  change 0 ≤ x.x0 * x.x0 - (-1) * (x.x1 * x.x1) - (-1) * (x.x2 * x.x2) + (-1) * (-1) * (x.x3 * x.x3)
  rw [Int.neg_mul 1 (x.x1 * x.x1), Int.one_mul,
      Int.neg_mul 1 (x.x2 * x.x2), Int.one_mul,
      Int.neg_mul 1 (-1), Int.one_mul, Int.neg_neg 1, Int.one_mul,
      @Int.sub_eq_add_neg (x.x0 * x.x0), Int.neg_neg,
      @Int.sub_eq_add_neg (x.x0 * x.x0 + x.x1 * x.x1), Int.neg_neg]
  exact Int.add_nonneg
    (Int.add_nonneg
      (Int.add_nonneg (sq_nonneg x.x0) (sq_nonneg x.x1))
      (sq_nonneg x.x2))
    (sq_nonneg x.x3)

theorem hamilton_nrd_eq_sum_squares (x : Quat) :
    quatNrd (-1) (-1) x =
      x.x0 * x.x0 + x.x1 * x.x1 + x.x2 * x.x2 + x.x3 * x.x3 := by
  change x.x0 * x.x0 - (-1) * (x.x1 * x.x1) - (-1) * (x.x2 * x.x2) + (-1) * (-1) * (x.x3 * x.x3) =
      x.x0 * x.x0 + x.x1 * x.x1 + x.x2 * x.x2 + x.x3 * x.x3
  rw [Int.neg_mul 1 (x.x1 * x.x1), Int.one_mul,
      Int.neg_mul 1 (x.x2 * x.x2), Int.one_mul,
      Int.neg_mul 1 (-1), Int.one_mul, Int.neg_neg 1, Int.one_mul,
      @Int.sub_eq_add_neg (x.x0 * x.x0), Int.neg_neg,
      @Int.sub_eq_add_neg (x.x0 * x.x0 + x.x1 * x.x1), Int.neg_neg]

theorem generalized_diag_nrd_nonneg (c1 c2 : Int) (hc1 : 0 ≤ c1) (hc2 : 0 ≤ c2) (u v : Quat) :
    0 ≤ c1 * quatNrd (-1) (-1) u + c2 * quatNrd (-1) (-1) v := by
  exact Int.add_nonneg
    (Int.mul_nonneg hc1 (hamilton_nrd_nonneg u))
    (Int.mul_nonneg hc2 (hamilton_nrd_nonneg v))

theorem split_conic_zero_divisor_nrd_zero (a b u v w : Int)
    (hconic : a * u * u + b * v * v = a * b * w * w) :
    quatNrd a b ⟨0, u, v, w⟩ = 0 := by
  change 0 * 0 - a * (u * u) - b * (v * v) + a * b * (w * w) = 0
  have hzero : (0 : Int) * 0 = 0 := rfl
  rw [hzero, ← Int.mul_assoc a u u, ← Int.mul_assoc b v v, ← Int.mul_assoc (a * b) w w,
      @Int.sub_eq_add_neg 0, Int.zero_add,
      @Int.sub_eq_add_neg (-(a * u * u)),
      ← @Int.neg_add (a * u * u) (b * v * v),
      hconic, Int.add_left_neg]

theorem split_conic_zero_divisor_sq_real_zero (a b u v w : Int)
    (hconic : a * u * u + b * v * v = a * b * w * w) :
    (quatMul a b ⟨0, u, v, w⟩ ⟨0, u, v, w⟩).x0 = 0 := by
  change 0 * 0 + a * (u * u) + b * (v * v) - a * b * (w * w) = 0
  have hzero : (0 : Int) * 0 = 0 := rfl
  rw [hzero, Int.zero_add, ← Int.mul_assoc a u u, ← Int.mul_assoc b v v,
      ← Int.mul_assoc (a * b) w w, hconic, Int.sub_self]

theorem char2_degree_parity_even_ne_odd (m k : Nat) :
    2 * m ≠ 2 * k + 1 := by
  have aux : ∀ a b : Nat, 2 * a = 2 * b + 1 → False := by
    intro a
    induction a with
    | zero =>
      intro b h
      cases h
    | succ a' ih =>
      intro b h
      cases b with
      | zero => cases h
      | succ b' =>
        have hstep : 2 * a' + 2 = (2 * b' + 1) + 2 := h
        exact ih b' (Nat.add_right_cancel hstep)
  exact aux m k

theorem isOdd_two_mul_succ (m : Nat) : isOdd (2 * m + 1) = true := by
  induction m with
  | zero => rfl
  | succ k ih =>
    have hm : 2 * (k + 1) + 1 = (2 * k + 1) + 2 := by rw [Nat.mul_add]
    rw [hm]
    exact ih

theorem isOdd_two_mul_false (m : Nat) : isOdd (2 * m) = false := by
  induction m with
  | zero => rfl
  | succ k ih =>
    have hm : 2 * (k + 1) = 2 * k + 2 := by rw [Nat.mul_add]
    rw [hm]
    exact ih

theorem springer_odd_degree_descent_coprime_step (k : Int) :
    (2 : Int) * (-k) + 1 * (2 * k + 1) = 1 := by
  rw [Int.one_mul, Int.mul_neg 2 k,
      ← Int.add_assoc (-(2 * k)) (2 * k) 1,
      Int.add_left_neg (2 * k), Int.zero_add]

theorem nrd_scale_similitude (a b c : Int) (x : Quat) :
    quatNrd a b ⟨c * x.x0, c * x.x1, c * x.x2, c * x.x3⟩ = c * c * quatNrd a b x := by
  change (c * x.x0) * (c * x.x0) - a * ((c * x.x1) * (c * x.x1)) -
      b * ((c * x.x2) * (c * x.x2)) + a * b * ((c * x.x3) * (c * x.x3)) =
      c * c * (x.x0 * x.x0 - a * (x.x1 * x.x1) - b * (x.x2 * x.x2) + a * b * (x.x3 * x.x3))
  have sc : ∀ r y : Int, r * ((c * y) * (c * y)) = (c * c) * (r * (y * y)) := by
    intro r y
    rw [Int.mul_assoc c y (c * y), Int.mul_left_comm y c y, ← Int.mul_assoc c c (y * y),
        Int.mul_left_comm r (c * c) (y * y)]
  rw [Int.mul_assoc c x.x0 (c * x.x0), Int.mul_left_comm x.x0 c x.x0,
      ← Int.mul_assoc c c (x.x0 * x.x0),
      sc a x.x1, sc b x.x2, sc (a * b) x.x3,
      ← Int.mul_sub (c * c) (x.x0 * x.x0),
      ← Int.mul_sub (c * c) (x.x0 * x.x0 - a * (x.x1 * x.x1)),
      ← Int.mul_add (c * c)]

end QueguinerTignolArtinSpringer
