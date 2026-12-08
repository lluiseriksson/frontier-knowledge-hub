namespace CurvedLieCounitalHomotopy

def coidealStep (f g : Int) : Int := f - g

def telescTerm (g h f : Int) : Int := g * h + h * f

def curvedSquare (theta x : Int) : Int := -(theta * x)

def twistArity (n : Nat) : Prop := 1 ≤ n

theorem char0_counit_diff_zero (v : Int) (h : v = 2 * v) : v = 0 := by
  have h1 : 2 * v - v = v - v := by
    rw [← h]
  rw [Int.two_mul v, Int.add_sub_cancel v v, Int.sub_self v] at h1
  exact h1

theorem coideal_step_deg1 (f g : Int) :
    f - g = coidealStep f g := by rfl

theorem coideal_step_deg2 (f g : Int) :
    f * f - g * g = (f - g) * f + g * (f - g) := by
  rw [Int.sub_mul, Int.mul_sub, Int.mul_comm g f]
  rw [@Int.sub_eq_add_neg (f * f) (f * g), @Int.sub_eq_add_neg (f * g) (g * g)]
  rw [Int.add_assoc (f * f) (-(f * g)) (f * g + -(g * g))]
  rw [← Int.add_assoc (-(f * g)) (f * g) (-(g * g)), Int.add_left_neg (f * g), Int.zero_add]
  exact (@Int.sub_eq_add_neg (f * f) (g * g)).symm

theorem coideal_diff_zero_when_eq (f : Int) : coidealStep f f = 0 := by
  exact Int.sub_self f

theorem coideal_step_antisymm (f g : Int) :
    coidealStep f g + coidealStep g f = 0 := by
  unfold coidealStep
  rw [@Int.sub_eq_add_neg f g, @Int.sub_eq_add_neg g f]
  rw [Int.add_assoc f (-g) (g + -f), ← Int.add_assoc (-g) g (-f)]
  rw [Int.add_left_neg g, Int.zero_add, Int.add_right_neg f]

theorem curved_square_zero_when_uncurved (x : Int) :
    curvedSquare 0 x = 0 := by
  unfold curvedSquare
  rw [Int.zero_mul, Int.neg_zero]

theorem curved_square_linear_x (theta x y : Int) :
    curvedSquare theta (x + y) = curvedSquare theta x + curvedSquare theta y := by
  unfold curvedSquare
  rw [Int.mul_add, @Int.neg_add (theta * x) (theta * y)]

theorem curved_square_linear_theta (t1 t2 x : Int) :
    curvedSquare (t1 + t2) x = curvedSquare t1 x + curvedSquare t2 x := by
  unfold curvedSquare
  rw [Int.add_mul, @Int.neg_add (t1 * x) (t2 * x)]

theorem curved_square_neg_x (theta x : Int) :
    curvedSquare theta (-x) = -curvedSquare theta x := by
  unfold curvedSquare
  rw [Int.mul_neg, Int.neg_neg]

theorem jacobi_scalar_cancel (a b c : Int) :
    (a * b - b * a) + (b * c - c * b) + (c * a - a * c) = 0 := by
  rw [Int.mul_comm b a, Int.mul_comm c b, Int.mul_comm a c]
  rw [Int.sub_self, Int.sub_self, Int.sub_self, Int.add_zero, Int.add_zero]

theorem bracket_antisymm_concrete (x y : Int) :
    (x - y) + (y - x) = 0 := by
  exact coideal_step_antisymm x y

theorem bar_cobar_arity_pos (n : Nat) (h : 1 ≤ n) : twistArity n := by exact h

theorem counit_compat_product (a b : Int) (ha : a = 0) : a * b = 0 := by
  rw [ha, Int.zero_mul]

theorem closed_ideal_theta_zero (t : Int) (h : t = 0) : -(t * t) = 0 := by
  rw [h, Int.mul_zero, Int.neg_zero]

theorem coproduct_gluing_match (t1 t2 t : Int) (h1 : t1 = t) (h2 : t2 = t) :
    t1 - t2 = 0 := by
  rw [h1, h2, Int.sub_self]

theorem initial_object_theta_deg : (-1 : Int) < 0 := by decide

theorem char0_double_nonzero (v : Int) (hv : v ≠ 0) : 2 * v ≠ v := by
  intro heq
  exact hv (char0_counit_diff_zero v heq.symm)

theorem filration_step_monotone (n : Nat) : n ≤ n + 1 := by
  exact Nat.le_succ n

theorem initial_zero_counit_terminal : (0 : Int) + 0 = 0 := by rfl

theorem product_bracket_orthogonal_zero (a : Int) : a * 0 - 0 * a = 0 := by
  rw [Int.mul_zero, Int.zero_mul, Int.sub_self]

end CurvedLieCounitalHomotopy
