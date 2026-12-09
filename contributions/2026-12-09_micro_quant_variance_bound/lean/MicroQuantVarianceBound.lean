/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10988
  Kandala et al. — Microcontroller Graphics Blend Weights & Uniform Quantization Variance 1/12
  (20 theorems, Init-only).
-/

namespace MicroQuantVarianceBound

def quantErr2Sq (u x : Int) : Int := (2 * x - u) * (2 * x - u)

def blendDen (prev w : Int) : Int := prev + w

def blendExcess (prev w : Int) : Int := blendDen prev w - w

def integralVar12 (u : Int) : Int := u * u

theorem mq_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem quantErr2Sq_nonneg (u x : Int) : 0 <= quantErr2Sq u x := by
  unfold quantErr2Sq
  exact mq_sq_nonneg _

theorem quantErr2Sq_symm (u x : Int) : quantErr2Sq u (u - x) = quantErr2Sq u x := by
  unfold quantErr2Sq
  have h1 : 2 * (u - x) - u = u - 2 * x := by
    rw [Int.mul_sub 2 u x, Int.two_mul u]
    rw [@Int.sub_eq_add_neg (u + u) (2 * x), @Int.sub_eq_add_neg (u + u + -(2 * x)) u]
    rw [Int.add_assoc (u + u) (-(2 * x)) (-u), Int.add_comm (-(2 * x)) (-u)]
    rw [<- Int.add_assoc (u + u) (-u) (-(2 * x)), Int.add_assoc u u (-u), Int.add_right_neg, Int.add_zero]
    rw [<- @Int.sub_eq_add_neg u (2 * x)]
  have h2 : u - 2 * x = -(2 * x - u) := by
    rw [@Int.sub_eq_add_neg (2 * x) u, @Int.neg_add (2 * x) (-u), Int.neg_neg, Int.add_comm (-(2 * x)) u]
    rw [<- @Int.sub_eq_add_neg u (2 * x)]
  rw [h1, h2, Int.neg_mul_neg]

theorem quantErr2Sq_zero_mid (h : Int) : quantErr2Sq (2 * h) h = 0 := by
  unfold quantErr2Sq
  rw [Int.sub_self, Int.mul_zero]

theorem quantErr2Sq_endpoints (u : Int) : quantErr2Sq u 0 = u * u /\ quantErr2Sq u u = u * u := by
  unfold quantErr2Sq
  apply And.intro
  · rw [Int.mul_zero, Int.zero_sub, Int.neg_mul_neg]
  · rw [Int.two_mul u, Int.add_sub_cancel]

theorem quantErr2Sq_bound {u x : Int} (hx0 : 0 <= x) (hxu : x <= u) :
    quantErr2Sq u x <= u * u := by
  unfold quantErr2Sq
  have hi1 : -u <= 2 * x - u := by
    apply Int.le_of_sub_nonneg
    rw [@Int.sub_eq_add_neg (2 * x - u) (-u), Int.neg_neg, @Int.sub_eq_add_neg (2 * x) u]
    rw [Int.add_assoc (2 * x) (-u) u, Int.add_left_neg, Int.add_zero]
    exact Int.mul_nonneg (by decide) hx0
  have hi2 : 2 * x - u <= u := by
    have hm : 2 * x <= 2 * u := Int.mul_le_mul_of_nonneg_left hxu (by decide)
    have ha := Int.sub_le_sub_right hm u
    rw [Int.two_mul u, Int.add_sub_cancel] at ha
    exact ha
  match Int.le_total 0 (2 * x - u) with
  | Or.inl hpos =>
    exact Int.le_trans (Int.mul_le_mul_of_nonneg_left hi2 hpos)
      (Int.mul_le_mul_of_nonneg_right hi2 (Int.le_trans hpos hi2))
  | Or.inr hneg =>
    have hnn : 0 <= -(2 * x - u) := Int.neg_nonneg_of_nonpos hneg
    have hle : -(2 * x - u) <= u := by
      have hn := Int.neg_le_neg hi1
      rw [Int.neg_neg] at hn
      exact hn
    rw [<- Int.neg_mul_neg (2 * x - u) (2 * x - u)]
    have hu : 0 <= u := Int.le_trans hx0 hxu
    exact Int.le_trans (Int.mul_le_mul_of_nonneg_left hle hnn) (Int.mul_le_mul_of_nonneg_right hle hu)

theorem quantErr2Sq_scale (k u x : Int) : quantErr2Sq (k * u) (k * x) = k * k * quantErr2Sq u x := by
  unfold quantErr2Sq
  have h1 : 2 * (k * x) - k * u = k * (2 * x - u) := by
    rw [<- Int.mul_assoc 2 k x, Int.mul_comm 2 k, Int.mul_assoc k 2 x, <- Int.mul_sub k (2 * x) u]
  rw [h1, Int.mul_assoc k (2 * x - u) (k * (2 * x - u)), Int.mul_comm (2 * x - u) (k * (2 * x - u))]
  rw [Int.mul_assoc k (2 * x - u) (2 * x - u), <- Int.mul_assoc k k ((2 * x - u) * (2 * x - u))]

theorem blendDen_nonneg {prev w : Int} (hp : 0 <= prev) (hw : 0 <= w) : 0 <= blendDen prev w :=
  Int.add_nonneg hp hw

theorem blendDen_ge_w {prev w : Int} (hp : 0 <= prev) : w <= blendDen prev w := by
  unfold blendDen
  have h := Int.add_le_add_right hp w
  rw [Int.zero_add] at h
  exact h

theorem blendDen_ge_prev {prev w : Int} (hw : 0 <= w) : prev <= blendDen prev w := by
  unfold blendDen
  have h := Int.add_le_add_left hw prev
  rw [Int.add_zero] at h
  exact h

theorem blendExcess_eq_prev (prev w : Int) : blendExcess prev w = prev := by
  unfold blendExcess blendDen
  exact Int.add_sub_cancel prev w

theorem blendDen_zero_prev (w : Int) : blendDen 0 w = w := Int.zero_add w

theorem blendDen_zero_w (prev : Int) : blendDen prev 0 = prev := Int.add_zero prev

theorem blendDen_mono {p1 p2 w1 w2 : Int} (hp : p1 <= p2) (hw : w1 <= w2) :
    blendDen p1 w1 <= blendDen p2 w2 :=
  Int.add_le_add hp hw

theorem blendDen_scale (c prev w : Int) : blendDen (c * prev) (c * w) = c * blendDen prev w :=
  (Int.mul_add c prev w).symm

theorem integralVar12_nonneg (u : Int) : 0 <= integralVar12 u := mq_sq_nonneg u

theorem integralVar12_unit : integralVar12 1 = 1 := rfl

theorem integralVar12_scale (k u : Int) : integralVar12 (k * u) = k * k * integralVar12 u := by
  unfold integralVar12
  rw [Int.mul_assoc k u (k * u), Int.mul_comm u (k * u), Int.mul_assoc k u u, <- Int.mul_assoc k k (u * u)]

theorem integralVar12_even (u : Int) : integralVar12 (-u) = integralVar12 u :=
  Int.neg_mul_neg u u

theorem blendDen_comm (prev w : Int) : blendDen w prev = blendDen prev w := Int.add_comm w prev

end MicroQuantVarianceBound
