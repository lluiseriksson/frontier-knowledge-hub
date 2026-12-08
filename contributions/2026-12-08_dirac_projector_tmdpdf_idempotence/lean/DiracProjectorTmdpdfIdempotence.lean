/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11254
  Gao, He, Mukherjee, Petreczky & Zhao — Dirac (1 plus-or-minus gamma^t)/2 Projector Algebra
  (20 theorems, Init-only).
-/

namespace DiracProjectorTmdpdfIdempotence

def mul0 (a1 b1 a2 b2 : Int) : Int := a1 * a2 + b1 * b2

def mul1 (a1 b1 a2 b2 : Int) : Int := a1 * b2 + b1 * a2

def dNorm (a b : Int) : Int := a * a - b * b

theorem plus_idem_0 : mul0 1 1 1 1 = 2 := rfl

theorem plus_idem_1 : mul1 1 1 1 1 = 2 := rfl

theorem minus_idem_0 : mul0 1 (-1) 1 (-1) = 2 := rfl

theorem minus_idem_1 : mul1 1 (-1) 1 (-1) = -2 := rfl

theorem plus_minus_ortho_0 : mul0 1 1 1 (-1) = 0 := rfl

theorem plus_minus_ortho_1 : mul1 1 1 1 (-1) = 0 := rfl

theorem completeness_0 : (1 : Int) + 1 = 2 := rfl

theorem completeness_1 : (1 : Int) + (-1) = 0 := rfl

theorem mul0_comm (a1 b1 a2 b2 : Int) : mul0 a1 b1 a2 b2 = mul0 a2 b2 a1 b1 := by
  unfold mul0
  rw [Int.mul_comm a1 a2, Int.mul_comm b1 b2]

theorem mul1_comm (a1 b1 a2 b2 : Int) : mul1 a1 b1 a2 b2 = mul1 a2 b2 a1 b1 := by
  unfold mul1
  rw [Int.mul_comm a1 b2, Int.mul_comm b1 a2, Int.add_comm (b2 * a1) (a2 * b1)]

theorem mul0_proj_plus (a b : Int) : mul0 a b 1 1 = a + b := by
  unfold mul0
  rw [Int.mul_one, Int.mul_one]

theorem mul1_proj_plus (a b : Int) : mul1 a b 1 1 = a + b := by
  unfold mul1
  rw [Int.mul_one, Int.mul_one]

theorem mul0_proj_minus (a b : Int) : mul0 a b 1 (-1) = a - b := by
  unfold mul0
  rw [Int.mul_one, Int.mul_neg, Int.mul_one, <- @Int.sub_eq_add_neg a b]

theorem mul1_proj_minus (a b : Int) : mul1 a b 1 (-1) = -(a - b) := by
  unfold mul1
  rw [Int.mul_neg, Int.mul_one, Int.mul_one, Int.add_comm (-a) b, <- @Int.sub_eq_add_neg b a, (Int.neg_sub a b).symm]

theorem dNorm_conj (a b : Int) : dNorm a (-b) = dNorm a b := by
  unfold dNorm
  rw [Int.neg_mul_neg]

theorem dNorm_plus_zero : dNorm 1 1 = 0 := rfl

theorem dNorm_minus_zero : dNorm 1 (-1) = 0 := rfl

theorem dNorm_split_proj (a b : Int) : mul0 a b 1 1 * mul0 a b 1 (-1) = dNorm a b := by
  rw [mul0_proj_plus, mul0_proj_minus]
  unfold dNorm
  rw [@Int.sub_eq_add_neg a b, Int.add_mul a b (a + -b), Int.mul_add a a (-b), Int.mul_add b a (-b)]
  rw [Int.mul_neg a b, Int.mul_neg b b, Int.mul_comm b a]
  rw [Int.add_assoc (a * a) (-(a * b)) (a * b + -(b * b))]
  rw [<- Int.add_assoc (-(a * b)) (a * b) (-(b * b)), Int.add_left_neg, Int.zero_add]
  rw [<- @Int.sub_eq_add_neg (a * a) (b * b)]

theorem dNorm_pure_time (a : Int) : dNorm a 0 = a * a := by
  unfold dNorm
  rw [Int.mul_zero, Int.sub_zero]

theorem dNorm_sample : dNorm 5 3 = 16 := rfl

end DiracProjectorTmdpdfIdempotence
