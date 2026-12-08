/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11380
  Bashkansky et al. — Coherent vs. Incoherent Speckle Optical Transport Bounds
  (20 theorems, Init-only).
-/

namespace SpeckleCoherentContrastBounds

def jIncoh2 (a1 a2 : Int) : Int := a1 * a1 + a2 * a2

def jCoh2 (a1 a2 : Int) : Int := (a1 + a2) * (a1 + a2)

def crossTerm2 (a1 a2 : Int) : Int := 2 * (a1 * a2)

theorem opt_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem jIncoh2_nonneg (a1 a2 : Int) : 0 <= jIncoh2 a1 a2 :=
  Int.add_nonneg (opt_sq_nonneg a1) (opt_sq_nonneg a2)

theorem jCoh2_nonneg (a1 a2 : Int) : 0 <= jCoh2 a1 a2 :=
  opt_sq_nonneg (a1 + a2)

theorem jIncoh2_comm (a1 a2 : Int) : jIncoh2 a1 a2 = jIncoh2 a2 a1 :=
  Int.add_comm (a1 * a1) (a2 * a2)

theorem jCoh2_comm (a1 a2 : Int) : jCoh2 a1 a2 = jCoh2 a2 a1 := by
  unfold jCoh2
  rw [Int.add_comm a1 a2]

theorem jCoh2_decomp (a1 a2 : Int) : jCoh2 a1 a2 = jIncoh2 a1 a2 + crossTerm2 a1 a2 := by
  unfold jCoh2 jIncoh2 crossTerm2
  rw [Int.add_mul a1 a2 (a1 + a2), Int.mul_add a1 a1 a2, Int.mul_add a2 a1 a2]
  rw [Int.mul_comm a2 a1, Int.add_assoc (a1 * a1) (a1 * a2) (a1 * a2 + a2 * a2)]
  rw [<- Int.add_assoc (a1 * a2) (a1 * a2) (a2 * a2), <- Int.two_mul (a1 * a2)]
  rw [<- Int.add_assoc (a1 * a1) (2 * (a1 * a2)) (a2 * a2)]
  rw [Int.add_assoc (a1 * a1) (2 * (a1 * a2)) (a2 * a2)]
  rw [Int.add_comm (2 * (a1 * a2)) (a2 * a2), <- Int.add_assoc (a1 * a1) (a2 * a2) (2 * (a1 * a2))]

theorem jCoh2_le_twice_incoh (a1 a2 : Int) : jCoh2 a1 a2 <= 2 * jIncoh2 a1 a2 := by
  have hsq : 0 <= (a1 - a2) * (a1 - a2) := opt_sq_nonneg (a1 - a2)
  have hL : 2 * jIncoh2 a1 a2 - jCoh2 a1 a2 = (a1 * a1 + a2 * a2) + -(2 * (a1 * a2)) := by
    rw [jCoh2_decomp a1 a2]
    unfold jIncoh2 crossTerm2
    rw [Int.two_mul (a1 * a1 + a2 * a2)]
    rw [@Int.sub_eq_add_neg ((a1 * a1 + a2 * a2) + (a1 * a1 + a2 * a2)) ((a1 * a1 + a2 * a2) + 2 * (a1 * a2))]
    rw [@Int.neg_add (a1 * a1 + a2 * a2) (2 * (a1 * a2))]
    rw [Int.add_assoc (a1 * a1 + a2 * a2) (a1 * a1 + a2 * a2) (-(a1 * a1 + a2 * a2) + -(2 * (a1 * a2)))]
    rw [<- Int.add_assoc (a1 * a1 + a2 * a2) (-(a1 * a1 + a2 * a2)) (-(2 * (a1 * a2)))]
    rw [Int.add_right_neg, Int.zero_add]
  have hR : (a1 - a2) * (a1 - a2) = (a1 * a1 + a2 * a2) + -(2 * (a1 * a2)) := by
    rw [Int.sub_mul a1 a2 (a1 - a2), Int.mul_sub a1 a1 a2, Int.mul_sub a2 a1 a2, Int.mul_comm a2 a1]
    rw [@Int.sub_eq_add_neg (a1 * a1 - a1 * a2) (a1 * a2 - a2 * a2), @Int.neg_sub (a1 * a2) (a2 * a2)]
    rw [@Int.sub_eq_add_neg (a1 * a1) (a1 * a2), @Int.sub_eq_add_neg (a2 * a2) (a1 * a2)]
    rw [Int.add_assoc (a1 * a1) (-(a1 * a2)) (a2 * a2 + -(a1 * a2))]
    rw [Int.add_comm (-(a1 * a2)) (a2 * a2 + -(a1 * a2)), Int.add_assoc (a2 * a2) (-(a1 * a2)) (-(a1 * a2))]
    rw [<- Int.add_assoc (a1 * a1) (a2 * a2) (-(a1 * a2) + -(a1 * a2))]
    rw [<- @Int.neg_add (a1 * a2) (a1 * a2), <- Int.two_mul (a1 * a2)]
  have hid : 2 * jIncoh2 a1 a2 - jCoh2 a1 a2 = (a1 - a2) * (a1 - a2) := by
    rw [hL, hR]
  have hnn : 0 <= 2 * jIncoh2 a1 a2 - jCoh2 a1 a2 := by
    rw [hid]
    exact hsq
  exact Int.le_of_sub_nonneg hnn

theorem jCoh2_destructive (a : Int) : jCoh2 a (-a) = 0 := by
  unfold jCoh2
  rw [Int.add_right_neg, Int.mul_zero]

theorem jCoh2_constructive (a : Int) : jCoh2 a a = 2 * jIncoh2 a a := by
  unfold jCoh2 jIncoh2
  rw [<- Int.two_mul a, <- Int.two_mul (a * a), Int.mul_assoc 2 a (2 * a)]
  rw [<- Int.mul_assoc a 2 a, Int.mul_comm a 2, Int.mul_assoc 2 a a]

theorem jIncoh2_even (a1 a2 : Int) : jIncoh2 (-a1) (-a2) = jIncoh2 a1 a2 := by
  unfold jIncoh2
  rw [Int.neg_mul_neg a1 a1, Int.neg_mul_neg a2 a2]

theorem jCoh2_even (a1 a2 : Int) : jCoh2 (-a1) (-a2) = jCoh2 a1 a2 := by
  unfold jCoh2
  rw [<- @Int.neg_add a1 a2, Int.neg_mul_neg]

theorem jIncoh2_zero_second (a1 : Int) : jIncoh2 a1 0 = a1 * a1 := Int.add_zero _

theorem jCoh2_zero_second (a1 : Int) : jCoh2 a1 0 = a1 * a1 := by
  unfold jCoh2
  rw [Int.add_zero]

theorem crossTerm2_zero_first (a2 : Int) : crossTerm2 0 a2 = 0 := by
  unfold crossTerm2
  rw [Int.zero_mul, Int.mul_zero]

theorem crossTerm2_comm (a1 a2 : Int) : crossTerm2 a1 a2 = crossTerm2 a2 a1 := by
  unfold crossTerm2
  rw [Int.mul_comm a1 a2]

theorem crossTerm2_nonneg {a1 a2 : Int} (h1 : 0 <= a1) (h2 : 0 <= a2) : 0 <= crossTerm2 a1 a2 :=
  Int.mul_nonneg (Int.le_of_lt (by decide : (0 : Int) < 2)) (Int.mul_nonneg h1 h2)

theorem jIncoh2_ge_first (a1 a2 : Int) : a1 * a1 <= jIncoh2 a1 a2 := by
  unfold jIncoh2
  have h := Int.add_le_add_left (opt_sq_nonneg a2) (a1 * a1)
  rw [Int.add_zero] at h
  exact h

theorem jIncoh2_sample : jIncoh2 3 4 = 25 := rfl

theorem jCoh2_sample : jCoh2 3 4 = 49 := rfl

theorem crossTerm2_sample : crossTerm2 3 4 = 24 := rfl

end SpeckleCoherentContrastBounds
