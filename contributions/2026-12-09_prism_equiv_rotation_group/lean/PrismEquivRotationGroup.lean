/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11085
  Peng et al. — PRISM Equivariant Linear Operator & Orthogonal Norm Laws
  (20 theorems, Init-only).
-/

namespace PrismEquivRotationGroup

def rotX (c s x y : Int) : Int := c * x - s * y

def rotY (c s x y : Int) : Int := s * x + c * y

def vecSq (x y : Int) : Int := x * x + y * y

theorem rot_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem rotX_id (x y : Int) : rotX 1 0 x y = x := by
  unfold rotX
  rw [Int.one_mul, Int.zero_mul, Int.sub_zero]

theorem rotY_id (x y : Int) : rotY 1 0 x y = y := by
  unfold rotY
  rw [Int.zero_mul, Int.one_mul, Int.zero_add]

theorem rotX_neg_pi (x y : Int) : rotX (-1) 0 x y = -x := by
  unfold rotX
  rw [Int.neg_mul 1 x, Int.one_mul, Int.zero_mul, Int.sub_zero]

theorem rotY_neg_pi (x y : Int) : rotY (-1) 0 x y = -y := by
  unfold rotY
  rw [Int.zero_mul, Int.neg_mul 1 y, Int.one_mul, Int.zero_add]

theorem rotX_quarter (x y : Int) : rotX 0 1 x y = -y := by
  unfold rotX
  rw [Int.zero_mul, Int.one_mul, Int.zero_sub]

theorem rotY_quarter (x y : Int) : rotY 0 1 x y = x := by
  unfold rotY
  rw [Int.one_mul, Int.zero_mul, Int.add_zero]

theorem rotX_equiv_scale (c s k x y : Int) :
    rotX c s (k * x) (k * y) = k * rotX c s x y := by
  unfold rotX
  rw [<- Int.mul_assoc c k x, Int.mul_comm c k, Int.mul_assoc k c x]
  rw [<- Int.mul_assoc s k y, Int.mul_comm s k, Int.mul_assoc k s y]
  rw [<- Int.mul_sub k (c * x) (s * y)]

theorem rotY_equiv_scale (c s k x y : Int) :
    rotY c s (k * x) (k * y) = k * rotY c s x y := by
  unfold rotY
  rw [<- Int.mul_assoc s k x, Int.mul_comm s k, Int.mul_assoc k s x]
  rw [<- Int.mul_assoc c k y, Int.mul_comm c k, Int.mul_assoc k c y]
  rw [<- Int.mul_add k (s * x) (c * y)]

theorem rotX_equiv_add (c s x1 y1 x2 y2 : Int) :
    rotX c s (x1 + x2) (y1 + y2) = rotX c s x1 y1 + rotX c s x2 y2 := by
  unfold rotX
  rw [Int.mul_add c x1 x2, Int.mul_add s y1 y2]
  rw [@Int.sub_eq_add_neg (c * x1 + c * x2) (s * y1 + s * y2), @Int.neg_add (s * y1) (s * y2)]
  rw [Int.add_assoc (c * x1) (c * x2) (-(s * y1) + -(s * y2)), Int.add_comm (c * x2) (-(s * y1) + -(s * y2))]
  rw [Int.add_assoc (-(s * y1)) (-(s * y2)) (c * x2), Int.add_comm (-(s * y2)) (c * x2)]
  rw [<- Int.add_assoc (c * x1) (-(s * y1)) (c * x2 + -(s * y2))]
  rw [<- @Int.sub_eq_add_neg (c * x1) (s * y1), <- @Int.sub_eq_add_neg (c * x2) (s * y2)]

theorem rotY_equiv_add (c s x1 y1 x2 y2 : Int) :
    rotY c s (x1 + x2) (y1 + y2) = rotY c s x1 y1 + rotY c s x2 y2 := by
  unfold rotY
  rw [Int.mul_add s x1 x2, Int.mul_add c y1 y2]
  rw [Int.add_assoc (s * x1) (s * x2) (c * y1 + c * y2), Int.add_comm (s * x2) (c * y1 + c * y2)]
  rw [Int.add_assoc (c * y1) (c * y2) (s * x2), Int.add_comm (c * y2) (s * x2)]
  rw [<- Int.add_assoc (s * x1) (c * y1) (s * x2 + c * y2)]

theorem rotX_equiv_linear (c s w1 w2 x1 y1 x2 y2 : Int) :
    w1 * rotX c s x1 y1 + w2 * rotX c s x2 y2 =
      rotX c s (w1 * x1 + w2 * x2) (w1 * y1 + w2 * y2) := by
  rw [rotX_equiv_add, rotX_equiv_scale, rotX_equiv_scale]

theorem rotY_equiv_linear (c s w1 w2 x1 y1 x2 y2 : Int) :
    w1 * rotY c s x1 y1 + w2 * rotY c s x2 y2 =
      rotY c s (w1 * x1 + w2 * x2) (w1 * y1 + w2 * y2) := by
  rw [rotY_equiv_add, rotY_equiv_scale, rotY_equiv_scale]

theorem prism_sqSub_expand (a b : Int) : (a - b) * (a - b) = (a * a + b * b) - 2 * (a * b) := by
  rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
  rw [@Int.sub_eq_add_neg (a * a) (a * b), @Int.sub_eq_add_neg (a * b) (b * b)]
  rw [@Int.sub_eq_add_neg (a * a + -(a * b)) (a * b + -(b * b)), @Int.neg_add (a * b) (-(b * b)), Int.neg_neg]
  rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b), <- Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
  rw [Int.add_comm (-(a * b) + -(a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
  rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b), <- @Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]

theorem prism_sqAdd_expand (a b : Int) : (a + b) * (a + b) = (a * a + b * b) + 2 * (a * b) := by
  rw [Int.add_mul a b (a + b), Int.mul_add a a b, Int.mul_add b a b, Int.mul_comm b a]
  rw [Int.add_assoc (a * a) (a * b) (a * b + b * b), <- Int.add_assoc (a * b) (a * b) (b * b)]
  rw [Int.add_comm (a * b + a * b) (b * b), <- Int.add_assoc (a * a) (b * b) (a * b + a * b)]
  rw [<- Int.two_mul (a * b)]

theorem rot_norm_identity (c s x y : Int) :
    vecSq (rotX c s x y) (rotY c s x y) = vecSq c s * vecSq x y := by
  unfold vecSq rotX rotY
  have hc : (c * x) * (s * y) = (s * x) * (c * y) := by
    have h1 : (c * x) * (s * y) = c * (s * (x * y)) := by
      rw [Int.mul_assoc c x (s * y), Int.mul_comm x (s * y), Int.mul_assoc s y x, Int.mul_comm y x]
    have h2 : (s * x) * (c * y) = c * (s * (x * y)) := by
      rw [Int.mul_assoc s x (c * y), Int.mul_comm x (c * y), Int.mul_assoc c y x, Int.mul_comm y x]
      rw [<- Int.mul_assoc s c (x * y), Int.mul_comm s c, Int.mul_assoc c s (x * y)]
    rw [h1, h2]
  rw [prism_sqSub_expand (c * x) (s * y), prism_sqAdd_expand (s * x) (c * y), hc]
  rw [@Int.sub_eq_add_neg ((c * x) * (c * x) + (s * y) * (s * y)) (2 * ((s * x) * (c * y)))]
  rw [Int.add_comm ((s * x) * (s * x) + (c * y) * (c * y)) (2 * ((s * x) * (c * y)))]
  rw [Int.add_assoc ((c * x) * (c * x) + (s * y) * (s * y)) (-(2 * ((s * x) * (c * y)))) _]
  rw [<- Int.add_assoc (-(2 * ((s * x) * (c * y)))) (2 * ((s * x) * (c * y))) _, Int.add_left_neg, Int.zero_add]
  have hsq : forall a b : Int, (a * b) * (a * b) = (a * a) * (b * b) := by
    intro a b
    rw [Int.mul_assoc a b (a * b), Int.mul_comm b (a * b), Int.mul_assoc a b b, <- Int.mul_assoc a a (b * b)]
  rw [hsq c x, hsq s y, hsq s x, hsq c y]
  rw [Int.add_assoc ((c * c) * (x * x)) ((s * s) * (y * y)) ((s * s) * (x * x) + (c * c) * (y * y))]
  rw [Int.add_comm ((s * s) * (y * y)) ((s * s) * (x * x) + (c * c) * (y * y))]
  rw [Int.add_assoc ((s * s) * (x * x)) ((c * c) * (y * y)) ((s * s) * (y * y))]
  rw [Int.add_comm ((c * c) * (y * y)) ((s * s) * (y * y))]
  rw [<- Int.add_assoc ((c * c) * (x * x)) ((s * s) * (x * x)) ((s * s) * (y * y) + (c * c) * (y * y))]
  rw [Int.add_comm ((s * s) * (y * y)) ((c * c) * (y * y))]
  rw [<- Int.add_mul (c * c) (s * s) (x * x), <- Int.add_mul (c * c) (s * s) (y * y)]
  rw [<- Int.mul_add (c * c + s * s) (x * x) (y * y)]

theorem rot_norm_unit {c s x y : Int} (hu : vecSq c s = 1) :
    vecSq (rotX c s x y) (rotY c s x y) = vecSq x y := by
  rw [rot_norm_identity, hu, Int.one_mul]

theorem rot_inverse_x {c s x y : Int} (hu : vecSq c s = 1) :
    rotX c (-s) (rotX c s x y) (rotY c s x y) = x := by
  unfold rotX rotY
  rw [Int.mul_sub c (c * x) (s * y), Int.neg_mul s (s * x + c * y), Int.mul_add s (s * x) (c * y)]
  rw [<- Int.mul_assoc c c x, <- Int.mul_assoc c s y, <- Int.mul_assoc s s x, <- Int.mul_assoc s c y]
  rw [Int.mul_comm s c]
  rw [@Int.sub_eq_add_neg (c * c * x) (c * s * y)]
  rw [@Int.sub_eq_add_neg (c * c * x + -(c * s * y)) (-(s * s * x + c * s * y)), Int.neg_neg]
  rw [Int.add_assoc (c * c * x) (-(c * s * y)) (s * s * x + c * s * y), Int.add_comm (-(c * s * y)) (s * s * x + c * s * y)]
  rw [Int.add_assoc (s * s * x) (c * s * y) (-(c * s * y)), Int.add_right_neg, Int.add_zero]
  rw [<- Int.add_mul (c * c) (s * s) x]
  have hn : c * c + s * s = 1 := hu
  rw [hn, Int.one_mul]

theorem rot_inverse_y {c s x y : Int} (hu : vecSq c s = 1) :
    rotY c (-s) (rotX c s x y) (rotY c s x y) = y := by
  unfold rotX rotY
  rw [Int.neg_mul s (c * x - s * y), Int.mul_sub s (c * x) (s * y), Int.mul_add c (s * x) (c * y)]
  rw [<- Int.mul_assoc s c x, <- Int.mul_assoc s s y, <- Int.mul_assoc c s x, <- Int.mul_assoc c c y]
  rw [Int.mul_comm s c]
  rw [@Int.sub_eq_add_neg (c * s * x) (s * s * y), @Int.neg_add (c * s * x) (-(s * s * y)), Int.neg_neg]
  rw [Int.add_assoc (-(c * s * x)) (s * s * y) (c * s * x + c * c * y)]
  rw [Int.add_comm (s * s * y) (c * s * x + c * c * y), Int.add_assoc (c * s * x) (c * c * y) (s * s * y)]
  rw [<- Int.add_assoc (-(c * s * x)) (c * s * x) (c * c * y + s * s * y), Int.add_left_neg, Int.zero_add]
  rw [<- Int.add_mul (c * c) (s * s) y]
  have hn : c * c + s * s = 1 := hu
  rw [hn, Int.one_mul]

theorem vecSq_nonneg (x y : Int) : 0 <= vecSq x y :=
  Int.add_nonneg (rot_sq_nonneg x) (rot_sq_nonneg y)

end PrismEquivRotationGroup
