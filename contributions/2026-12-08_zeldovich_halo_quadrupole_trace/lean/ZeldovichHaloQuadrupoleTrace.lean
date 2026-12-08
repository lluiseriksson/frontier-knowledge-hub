/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11263
  Escrivà, Harada, Kohri, Terada & Yoo — Zel'dovich Traceless Quadrupole Tensor
  (20 theorems, Init-only).
-/

namespace ZeldovichHaloQuadrupoleTrace

def qDiagScaled (yi2 r2 : Int) : Int := 3 * yi2 - r2

def qTraceScaled (a b c : Int) : Int :=
  qDiagScaled a (a + b + c) + qDiagScaled b (a + b + c) + qDiagScaled c (a + b + c)

def gwPowDen (q11 q12 q13 q21 q22 q23 q31 q32 q33 : Int) : Int :=
  q11 * q11 + q12 * q12 + q13 * q13 +
  q21 * q21 + q22 * q22 + q23 * q23 +
  q31 * q31 + q32 * q32 + q33 * q33

def zaAxis (d lam : Int) : Int := 1 - d * lam

theorem three_sum_sub (u v w s : Int) :
    (u - s) + (v - s) + (w - s) = (u + v + w) - (s + s + s) := by
  rw [@Int.sub_eq_add_neg u s, @Int.sub_eq_add_neg v s, @Int.sub_eq_add_neg w s]
  rw [@Int.sub_eq_add_neg (u + v + w) (s + s + s), @Int.neg_add (s + s) s, @Int.neg_add s s]
  rw [Int.add_assoc u (-s) (v + -s), Int.add_comm (-s) (v + -s), Int.add_assoc v (-s) (-s)]
  rw [<- Int.add_assoc u v (-s + -s), Int.add_assoc (u + v) (-s + -s) (w + -s)]
  rw [Int.add_comm (-s + -s) (w + -s), Int.add_assoc w (-s) (-s + -s)]
  rw [<- Int.add_assoc (u + v) w (-s + (-s + -s))]
  rw [Int.add_comm (-s) (-s + -s), Int.add_assoc (-s) (-s) (-s)]

private theorem three_eq_sum (x : Int) : x + x + x = 3 * x := by
  rw [show (3 : Int) = 2 + 1 from rfl, Int.add_mul 2 1 x, Int.two_mul x, Int.one_mul x]

theorem qTraceScaled_zero (a b c : Int) : qTraceScaled a b c = 0 := by
  unfold qTraceScaled qDiagScaled
  rw [three_sum_sub (3 * a) (3 * b) (3 * c) (a + b + c)]
  have h1 : 3 * a + 3 * b + 3 * c = 3 * (a + b + c) := by
    rw [<- Int.mul_add 3 a b, <- Int.mul_add 3 (a + b) c]
  rw [h1, three_eq_sum (a + b + c), Int.sub_self]

theorem qDiagScaled_isotropic (u : Int) : qDiagScaled u (u + u + u) = 0 := by
  unfold qDiagScaled
  rw [three_eq_sum u, Int.sub_self]

theorem qDiagScaled_longest {a b c : Int} (hab : b <= a) (hac : c <= a) :
    0 <= qDiagScaled a (a + b + c) := by
  unfold qDiagScaled
  have hbc : a + b + c <= a + a + a := Int.add_le_add (Int.add_le_add_left hab a) hac
  rw [three_eq_sum a] at hbc
  exact Int.sub_nonneg_of_le hbc

theorem qDiagScaled_shortest {a b c : Int} (hba : a <= b) (hca : a <= c) :
    qDiagScaled a (a + b + c) <= 0 := by
  unfold qDiagScaled
  have hbc : a + a + a <= a + b + c := Int.add_le_add (Int.add_le_add_left hba a) hca
  rw [three_eq_sum a] at hbc
  exact Int.sub_nonpos_of_le hbc

theorem qDiagScaled_pancake (b c : Int) : qDiagScaled 0 (0 + b + c) = -(b + c) := by
  unfold qDiagScaled
  rw [Int.mul_zero 3, Int.zero_add, Int.zero_sub]

theorem qDiagScaled_pancake_nonpos {b c : Int} (hb : 0 <= b) (hc : 0 <= c) :
    qDiagScaled 0 (0 + b + c) <= 0 := by
  rw [qDiagScaled_pancake]
  exact Int.neg_nonpos_of_nonneg (Int.add_nonneg hb hc)

theorem qDiagScaled_mono_axis {a1 a2 r2 : Int} (h : a1 <= a2) :
    qDiagScaled a1 r2 <= qDiagScaled a2 r2 :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left h (Int.le_of_lt (by decide : (0 : Int) < 3))) r2

theorem qDiagScaled_anti_trace {a r1 r2 : Int} (h : r1 <= r2) :
    qDiagScaled a r2 <= qDiagScaled a r1 :=
  Int.sub_le_sub_left h (3 * a)

theorem gw_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem gwPowDen_nonneg (q11 q12 q13 q21 q22 q23 q31 q32 q33 : Int) :
    0 <= gwPowDen q11 q12 q13 q21 q22 q23 q31 q32 q33 := by
  unfold gwPowDen
  exact Int.add_nonneg
    (Int.add_nonneg
      (Int.add_nonneg
        (Int.add_nonneg
          (Int.add_nonneg
            (Int.add_nonneg
              (Int.add_nonneg (Int.add_nonneg (gw_sq_nonneg q11) (gw_sq_nonneg q12)) (gw_sq_nonneg q13))
              (gw_sq_nonneg q21))
            (gw_sq_nonneg q22))
          (gw_sq_nonneg q23))
        (gw_sq_nonneg q31))
      (gw_sq_nonneg q32))
    (gw_sq_nonneg q33)

theorem gwPowDen_isotropic : gwPowDen 0 0 0 0 0 0 0 0 0 = 0 := rfl

theorem zaAxis_zero_growth (lam : Int) : zaAxis 0 lam = 1 := by
  unfold zaAxis
  rw [Int.zero_mul, Int.sub_zero]

theorem zaAxis_anti_lam {d l1 l2 : Int} (hd : 0 <= d) (hl : l1 <= l2) :
    zaAxis d l2 <= zaAxis d l1 :=
  Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left hl hd) 1

theorem zaAxis_collapse (l : Int) : zaAxis 1 l = 1 - l := by
  unfold zaAxis
  rw [Int.one_mul]

theorem zaAxis_collapse_hit : zaAxis 1 1 = 0 := rfl

theorem zaAxis_nonneg {d lam : Int} (h : d * lam <= 1) : 0 <= zaAxis d lam :=
  Int.sub_nonneg_of_le h

theorem qTraceScaled_sample : qTraceScaled 4 9 16 = 0 := rfl

theorem qDiagScaled_sample : qDiagScaled 16 (4 + 9 + 16) = 19 := rfl

theorem gwPowDen_sample : gwPowDen 1 0 0 0 1 0 0 0 (-2) = 6 := rfl

end ZeldovichHaloQuadrupoleTrace
