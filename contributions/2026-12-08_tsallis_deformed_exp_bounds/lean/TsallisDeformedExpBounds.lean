/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11210
  Kleber C. Mundim — Compact-Support d-Deformed Exponential & DOS Bounds
  (20 theorems, Init-only).
-/

namespace TsallisDeformedExpBounds

def expBase (d q : Int) : Int := 1 + d * q

def bernoulliGap (x : Int) : Int := (1 + x) * (1 + x) - (1 + 2 * x)

def dosDeformed (jMean g0 : Int) : Int := jMean * g0

theorem expBase_classical (q : Int) : expBase 0 q = 1 := by
  unfold expBase
  rw [Int.zero_mul, Int.add_zero]

theorem expBase_origin (d : Int) : expBase d 0 = 1 := by
  unfold expBase
  rw [Int.mul_zero, Int.add_zero]

theorem expBase_cutoff (d q : Int) (h : d * q = -1) : expBase d q = 0 := by
  unfold expBase
  rw [h, Int.add_right_neg]

theorem expBase_nonneg {d q : Int} (h : -1 <= d * q) : 0 <= expBase d q := by
  unfold expBase
  have ha := Int.add_le_add_left h 1
  rw [Int.add_right_neg] at ha
  exact ha

theorem expBase_mono_q {d q1 q2 : Int} (hd : 0 <= d) (hq : q1 <= q2) :
    expBase d q1 <= expBase d q2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hq hd) 1

theorem expBase_anti_q_negd {d q1 q2 : Int} (hd : d <= 0) (hq : q1 <= q2) :
    expBase d q2 <= expBase d q1 := by
  unfold expBase
  have hn : 0 <= -d := Int.neg_nonneg_of_nonpos hd
  have hm := Int.mul_le_mul_of_nonneg_left hq hn
  rw [Int.neg_mul d q1, Int.neg_mul d q2] at hm
  have h2 := Int.neg_le_neg hm
  rw [Int.neg_neg, Int.neg_neg] at h2
  exact Int.add_le_add_left h2 1

theorem bernoulliGap_eq_sq (x : Int) : bernoulliGap x = x * x := by
  unfold bernoulliGap
  rw [Int.add_mul 1 x (1 + x), Int.mul_add 1 1 x, Int.mul_add x 1 x]
  rw [Int.one_mul, Int.one_mul, Int.mul_one, Int.two_mul x]
  rw [<- Int.add_assoc (1 + x) x (x * x), Int.add_assoc 1 x x]
  rw [Int.add_comm (1 + (x + x)) (x * x), Int.add_sub_cancel]

theorem bernoulliGap_nonneg (x : Int) : 0 <= bernoulliGap x := by
  rw [bernoulliGap_eq_sq]
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem bernoulli_ineq (x : Int) : 1 + 2 * x <= (1 + x) * (1 + x) :=
  Int.le_of_sub_nonneg (bernoulliGap_nonneg x)

theorem bernoulliGap_even (x : Int) : bernoulliGap (-x) = bernoulliGap x := by
  rw [bernoulliGap_eq_sq, bernoulliGap_eq_sq, Int.neg_mul_neg]

theorem bernoulliGap_zero : bernoulliGap 0 = 0 := rfl

theorem dosDeformed_zero_band (jMean : Int) : dosDeformed jMean 0 = 0 :=
  Int.mul_zero jMean

theorem dosDeformed_uniform (g0 : Int) : dosDeformed 1 g0 = g0 :=
  Int.one_mul g0

theorem dosDeformed_nonneg {jMean g0 : Int} (hj : 0 <= jMean) (hg : 0 <= g0) :
    0 <= dosDeformed jMean g0 :=
  Int.mul_nonneg hj hg

theorem dosDeformed_le_g0 {jMean g0 : Int} (hj : jMean <= 1) (hg : 0 <= g0) :
    dosDeformed jMean g0 <= g0 := by
  unfold dosDeformed
  have hm := Int.mul_le_mul_of_nonneg_right hj hg
  rw [Int.one_mul] at hm
  exact hm

theorem dosDeformed_mono_j {j1 j2 g0 : Int} (hj : j1 <= j2) (hg : 0 <= g0) :
    dosDeformed j1 g0 <= dosDeformed j2 g0 :=
  Int.mul_le_mul_of_nonneg_right hj hg

theorem dosDeformed_add_g0 (jMean g1 g2 : Int) :
    dosDeformed jMean (g1 + g2) = dosDeformed jMean g1 + dosDeformed jMean g2 :=
  Int.mul_add jMean g1 g2

theorem expBase_sample : expBase 4 (-1) = -3 := rfl

theorem bernoulliGap_sample : bernoulliGap 5 = 25 := rfl

theorem dosDeformed_sample : dosDeformed 3 10 = 30 := rfl

end TsallisDeformedExpBounds
