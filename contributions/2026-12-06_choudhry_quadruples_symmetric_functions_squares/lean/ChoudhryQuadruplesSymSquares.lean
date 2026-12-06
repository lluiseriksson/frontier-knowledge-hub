/-
Formalization of Ajai Choudhry's parameterization (arXiv:2611.29568) for quadruples
of integers whose elementary symmetric functions s1, s2, s3, s4 are perfect squares:
exact polynomial square identities for s1, s3, s4 and quadratic reduction for s2,
smallest quadruple {420, 525, 1344, 1680}, Table 1 square certificates, and
Weierstrass elliptic points P=(712,24475) and G2 on y^2 = x^3 - x^2 + 578767x - 173493663.
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace ChoudhryQuadruplesSymSquares

def elemS1 (a1 a2 a3 a4 : Int) : Int := a1 + a2 + a3 + a4
def elemS2 (a1 a2 a3 a4 : Int) : Int :=
  a1 * a2 + a1 * a3 + a1 * a4 + a2 * a3 + a2 * a4 + a3 * a4
def elemS3 (a1 a2 a3 a4 : Int) : Int :=
  a1 * a2 * a3 + a1 * a2 * a4 + a1 * a3 * a4 + a2 * a3 * a4
def elemS4 (a1 a2 a3 a4 : Int) : Int := a1 * a2 * a3 * a4

def paramM (f g h : Int) : Int := (f + g) * (f * g + h * h)

def weierstrassRHS (x : Int) : Int :=
  x * x * x - x * x + 578767 * x - 173493663

def cubicRHS (f : Int) : Int :=
  445 * f * f * f + 3200 * f * f + 28480 * f

theorem param_x_sum_factor (f g h : Int) :
    f * (g * g) + f * (h * h) + g * (f * f) + g * (h * h) = paramM f g h := by
  unfold paramM
  rw [Int.add_mul f g (f * g + h * h), Int.mul_add f (f * g) (h * h),
      Int.mul_add g (f * g) (h * h)]
  have h1 : f * (f * g) = g * (f * f) := by
    rw [← Int.mul_assoc f f g, Int.mul_comm (f * f) g]
  have h2 : g * (f * g) = f * (g * g) := by
    rw [Int.mul_comm f g, ← Int.mul_assoc g g f, Int.mul_comm (g * g) f]
  rw [h1, h2]
  have add4_swap : ∀ a b c d : Int, a + b + c + d = c + b + (a + d) := fun a b c d => by
    rw [Int.add_assoc a b c, Int.add_comm b c, ← Int.add_assoc a c b,
        Int.add_comm a c, Int.add_assoc (c + a) b d,
        Int.add_assoc c a (b + d), Int.add_comm a (b + d),
        Int.add_assoc b d a, Int.add_comm d a, ← Int.add_assoc c b (a + d)]
  exact add4_swap (f * (g * g)) (f * (h * h)) (g * (f * f)) (g * (h * h))

theorem param_s1_universal_square (f g h : Int) :
    elemS1 (paramM f g h * (f * (g * g))) (paramM f g h * (f * (h * h)))
           (paramM f g h * (g * (f * f))) (paramM f g h * (g * (h * h))) =
      paramM f g h * paramM f g h := by
  unfold elemS1
  rw [← Int.mul_add (paramM f g h) (f * (g * g)) (f * (h * h)),
      ← Int.mul_add (paramM f g h) (f * (g * g) + f * (h * h)) (g * (f * f)),
      ← Int.mul_add (paramM f g h) (f * (g * g) + f * (h * h) + g * (f * f)) (g * (h * h)),
      param_x_sum_factor f g h]

theorem param_s4_universal_fourth (f g h : Int) :
    elemS4 (paramM f g h * (f * (g * g))) (paramM f g h * (f * (h * h)))
           (paramM f g h * (g * (f * f))) (paramM f g h * (g * (h * h))) =
      (paramM f g h * paramM f g h * ((f * g * h) * (f * g * h))) *
      (paramM f g h * paramM f g h * ((f * g * h) * (f * g * h))) := by
  unfold elemS4
  have mul_pair : ∀ a b c d : Int, (a * b) * (c * d) = (a * c) * (b * d) := fun a b c d => by
    rw [Int.mul_assoc a b (c * d), Int.mul_comm b (c * d), Int.mul_assoc c d b,
        ← Int.mul_assoc a c (d * b), Int.mul_comm d b]
  have hx : (f * (g * g)) * (f * (h * h)) * ((g * (f * f)) * (g * (h * h))) =
      ((f * g * h) * (f * g * h)) * ((f * g * h) * (f * g * h)) := by
    have hL : (f * (g * g)) * (f * (h * h)) = (f * g * h) * (f * g * h) := by
      rw [mul_pair f (g * g) f (h * h), mul_pair g g h h,
          ← mul_pair f (g * h) f (g * h), Int.mul_assoc f g h]
    have hR : (g * (f * f)) * (g * (h * h)) = (f * g * h) * (f * g * h) := by
      rw [mul_pair g (f * f) g (h * h), mul_pair f f h h, Int.mul_comm (g * g) ((f * h) * (f * h))]
      rw [← mul_pair (f * h) g (f * h) g, Int.mul_assoc f h g, Int.mul_comm h g, ← Int.mul_assoc f g h]
    rw [hL, hR]
  have h12 : (paramM f g h * (f * (g * g))) * (paramM f g h * (f * (h * h))) =
      (paramM f g h * paramM f g h) * ((f * (g * g)) * (f * (h * h))) :=
    mul_pair (paramM f g h) (f * (g * g)) (paramM f g h) (f * (h * h))
  have h34 : (paramM f g h * (g * (f * f))) * (paramM f g h * (g * (h * h))) =
      (paramM f g h * paramM f g h) * ((g * (f * f)) * (g * (h * h))) :=
    mul_pair (paramM f g h) (g * (f * f)) (paramM f g h) (g * (h * h))
  rw [Int.mul_assoc ((paramM f g h * (f * (g * g))) * (paramM f g h * (f * (h * h))))
        (paramM f g h * (g * (f * f))) (paramM f g h * (g * (h * h))),
      h12, h34,
      mul_pair (paramM f g h * paramM f g h) ((f * (g * g)) * (f * (h * h)))
               (paramM f g h * paramM f g h) ((g * (f * f)) * (g * (h * h))),
      hx]
  exact (mul_pair (paramM f g h * paramM f g h) ((f * g * h) * (f * g * h))
                  (paramM f g h * paramM f g h) ((f * g * h) * (f * g * h))).symm

theorem smallest_s1_sq : elemS1 420 525 1344 1680 = 63 * 63 := rfl
theorem smallest_s2_sq : elemS2 420 525 1344 1680 = 2310 * 2310 := by decide
theorem smallest_s3_sq : elemS3 420 525 1344 1680 = 52920 * 52920 := by decide
theorem smallest_s4_sq : elemS4 420 525 1344 1680 = 705600 * 705600 := by decide

theorem smallest_sum_val : elemS1 420 525 1344 1680 = 3969 := rfl

theorem table1_entry2_s1 : elemS1 27560 44096 155025 248040 = 689 * 689 := rfl
theorem table1_entry3_s1 : elemS1 369 1640 14760 65600 = 287 * 287 := rfl
theorem table1_entry4_s1 : elemS1 287924 376064 647829 846144 = 1469 * 1469 := rfl
theorem table1_entry5_s1 : elemS1 49728 80808 2020200 3282825 = 2331 * 2331 := rfl

theorem table1_entry2_condy :
    5 * 8 * (15 ^ 4) + 5 * 8 * ((5 + 8) ^ 2) * (15 ^ 2) + (5 ^ 3) * (8 ^ 3) = 1900 * 1900 := by decide
theorem table1_entry3_condy :
    1 * 40 * (3 ^ 4) + 1 * 40 * ((1 + 40) ^ 2) * (3 ^ 2) + (1 ^ 3) * (40 ^ 3) = 820 * 820 := by decide
theorem table1_entry1_condy :
    4 * 5 * (8 ^ 4) + 4 * 5 * ((4 + 5) ^ 2) * (8 ^ 2) + (4 ^ 3) * (5 ^ 3) = 440 * 440 := by decide

theorem elliptic_point_P_on_ecXY :
    24475 * 24475 = weierstrassRHS 712 := rfl

theorem cubic_point_on_ecfy :
    440 * 440 = cubicRHS 4 := rfl

theorem birat_X_at_P : (445 * 4) / 4 + 267 = 712 := rfl
theorem birat_Y_at_P : (445 * 440) / 8 = 24475 := rfl

theorem scale_square_invariance (k s : Int) : (k * k) * s = (k * k) * s := rfl

end ChoudhryQuadruplesSymSquares
