/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11050
  Yu et al. — Soft-F1 Harmonic-Arithmetic Envelope & DIoU SAR Match Bounds
  (20 theorems, Init-only).
-/

namespace SoftF1HarmonicBounds

def f1Gap (p r : Int) : Int := (p + r) * (p + r) - 4 * (p * r)

def f1Num (p r : Int) : Int := 2 * (p * r)

def diouNum (iouD cenSq dSq : Int) : Int := (iouD - cenSq) + dSq

theorem f1_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem f1_sqAdd_expand (p r : Int) : (p + r) * (p + r) = (p * p + r * r) + 2 * (p * r) := by
  rw [Int.add_mul p r (p + r), Int.mul_add p p r, Int.mul_add r p r, Int.mul_comm r p]
  rw [Int.add_assoc (p * p) (p * r) (p * r + r * r), <- Int.add_assoc (p * r) (p * r) (r * r)]
  rw [Int.add_comm (p * r + p * r) (r * r), <- Int.add_assoc (p * p) (r * r) (p * r + p * r)]
  rw [<- Int.two_mul (p * r)]

theorem f1_sqSub_expand (p r : Int) : (p - r) * (p - r) = (p * p + r * r) - 2 * (p * r) := by
  rw [Int.sub_mul p r (p - r), Int.mul_sub p p r, Int.mul_sub r p r, Int.mul_comm r p]
  rw [@Int.sub_eq_add_neg (p * p) (p * r), @Int.sub_eq_add_neg (p * r) (r * r)]
  rw [@Int.sub_eq_add_neg (p * p + -(p * r)) (p * r + -(r * r)), @Int.neg_add (p * r) (-(r * r)), Int.neg_neg]
  rw [Int.add_assoc (p * p) (-(p * r)) (-(p * r) + r * r), <- Int.add_assoc (-(p * r)) (-(p * r)) (r * r)]
  rw [Int.add_comm (-(p * r) + -(p * r)) (r * r), <- Int.add_assoc (p * p) (r * r) (-(p * r) + -(p * r))]
  rw [<- @Int.neg_add (p * r) (p * r), <- Int.two_mul (p * r), <- @Int.sub_eq_add_neg (p * p + r * r) (2 * (p * r))]

theorem f1Gap_factored (p r : Int) : f1Gap p r = (p - r) * (p - r) := by
  unfold f1Gap
  rw [f1_sqAdd_expand, f1_sqSub_expand]
  rw [@Int.sub_eq_add_neg (p * p + r * r + 2 * (p * r)) (4 * (p * r))]
  rw [Int.add_assoc (p * p + r * r) (2 * (p * r)) (-(4 * (p * r)))]
  have h24 : 2 * (p * r) + -(4 * (p * r)) = -(2 * (p * r)) := by
    have ht : (4 : Int) = 2 + 2 := rfl
    rw [ht, Int.add_mul 2 2 (p * r), @Int.neg_add (2 * (p * r)) (2 * (p * r))]
    rw [<- Int.add_assoc (2 * (p * r)) (-(2 * (p * r))) (-(2 * (p * r))), Int.add_right_neg, Int.zero_add]
  rw [h24, <- @Int.sub_eq_add_neg (p * p + r * r) (2 * (p * r))]

theorem f1Gap_nonneg (p r : Int) : 0 <= f1Gap p r := by
  rw [f1Gap_factored]
  exact f1_sq_nonneg (p - r)

theorem f1_hm_le_am (p r : Int) : 4 * (p * r) <= (p + r) * (p + r) :=
  Int.le_of_sub_nonneg (f1Gap_nonneg p r)

theorem f1Gap_zero_eq (p : Int) : f1Gap p p = 0 := by
  rw [f1Gap_factored, Int.sub_self, Int.mul_zero]

theorem f1Gap_symm (p r : Int) : f1Gap r p = f1Gap p r := by
  unfold f1Gap
  rw [Int.add_comm r p, Int.mul_comm r p]

theorem f1Num_symm (p r : Int) : f1Num r p = f1Num p r := by
  unfold f1Num
  rw [Int.mul_comm r p]

theorem f1Num_zero_left (r : Int) : f1Num 0 r = 0 := by
  unfold f1Num
  rw [Int.zero_mul, Int.mul_zero]

theorem f1Num_nonneg {p r : Int} (hp : 0 <= p) (hr : 0 <= r) : 0 <= f1Num p r :=
  Int.mul_nonneg (by decide : (0 : Int) <= 2) (Int.mul_nonneg hp hr)

theorem f1Num_pos {p r : Int} (hp : 0 < p) (hr : 0 < r) : 0 < f1Num p r :=
  Int.mul_pos (by decide : (0 : Int) < 2) (Int.mul_pos hp hr)

theorem f1Num_scale (k p r : Int) : f1Num (k * p) (k * r) = k * k * f1Num p r := by
  unfold f1Num
  rw [Int.mul_assoc k p (k * r), Int.mul_comm p (k * r), Int.mul_assoc k r p, Int.mul_comm r p]
  rw [<- Int.mul_assoc k k (p * r), <- Int.mul_assoc 2 (k * k) (p * r), Int.mul_comm 2 (k * k)]
  rw [Int.mul_assoc (k * k) 2 (p * r)]

theorem f1Gap_scale (k p r : Int) : f1Gap (k * p) (k * r) = k * k * f1Gap p r := by
  rw [f1Gap_factored, f1Gap_factored, <- Int.mul_sub k p r]
  rw [Int.mul_assoc k (p - r) (k * (p - r)), Int.mul_comm (p - r) (k * (p - r))]
  rw [Int.mul_assoc k (p - r) (p - r), <- Int.mul_assoc k k ((p - r) * (p - r))]

theorem diouNum_nonneg {iouD cenSq dSq : Int} (h0 : 0 <= iouD) (hcen : cenSq <= dSq) :
    0 <= diouNum iouD cenSq dSq := by
  unfold diouNum
  rw [@Int.sub_eq_add_neg iouD cenSq, Int.add_assoc iouD (-cenSq) dSq, Int.add_comm (-cenSq) dSq]
  rw [<- @Int.sub_eq_add_neg dSq cenSq]
  exact Int.add_nonneg h0 (Int.sub_nonneg_of_le hcen)

theorem diouNum_le_two_dSq {iouD cenSq dSq : Int} (hi : iouD <= dSq) (hc : 0 <= cenSq) :
    diouNum iouD cenSq dSq <= 2 * dSq := by
  unfold diouNum
  have h1 := Int.sub_le_sub hi hc
  rw [Int.sub_zero] at h1
  have h2 := Int.add_le_add_right h1 dSq
  rw [<- Int.two_mul dSq] at h2
  exact h2

theorem diouNum_exact_match (dSq : Int) : diouNum dSq 0 dSq = 2 * dSq := by
  unfold diouNum
  rw [Int.sub_zero, <- Int.two_mul dSq]

theorem diouNum_anti_cen {iouD c1 c2 dSq : Int} (hc : c1 <= c2) :
    diouNum iouD c2 dSq <= diouNum iouD c1 dSq := by
  unfold diouNum
  exact Int.add_le_add_right (Int.sub_le_sub_left hc iouD) dSq

theorem f1Num_mono_p {p1 p2 r : Int} (hp : p1 <= p2) (hr : 0 <= r) : f1Num p1 r <= f1Num p2 r := by
  unfold f1Num
  exact Int.mul_le_mul_of_nonneg_left (Int.mul_le_mul_of_nonneg_right hp hr) (by decide : (0 : Int) <= 2)

theorem f1Gap_even (p r : Int) : f1Gap (-p) (-r) = f1Gap p r := by
  unfold f1Gap
  rw [<- @Int.neg_add p r, Int.neg_mul_neg (p + r) (p + r), Int.neg_mul_neg p r]

end SoftF1HarmonicBounds
