/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10951
  Xiao et al. — VoLoDSplat Cosine Feature Similarity & Composite RGB Loss Bounds
  (20 theorems, Init-only).
-/

namespace VoloSplatCosineLoss

def rgbLoss (l1 l2 mse lpips : Int) : Int := l1 * mse + l2 * lpips

def featDot2 (a1 a2 b1 b2 : Int) : Int := a1 * b1 + a2 * b2

def featNorm2 (a1 a2 : Int) : Int := a1 * a1 + a2 * a2

def featCross2 (a1 a2 b1 b2 : Int) : Int := a1 * b2 - a2 * b1

theorem vs_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem rgbLoss_nonneg {l1 l2 mse lpips : Int}
    (h1 : 0 <= l1) (h2 : 0 <= l2) (hm : 0 <= mse) (hp : 0 <= lpips) :
    0 <= rgbLoss l1 l2 mse lpips :=
  Int.add_nonneg (Int.mul_nonneg h1 hm) (Int.mul_nonneg h2 hp)

theorem rgbLoss_ge_mse {l1 l2 mse lpips : Int} (h2 : 0 <= l2) (hp : 0 <= lpips) :
    l1 * mse <= rgbLoss l1 l2 mse lpips := by
  unfold rgbLoss
  have h := Int.add_le_add_left (Int.mul_nonneg h2 hp) (l1 * mse)
  rw [Int.add_zero] at h
  exact h

theorem rgbLoss_ge_lpips {l1 l2 mse lpips : Int} (h1 : 0 <= l1) (hm : 0 <= mse) :
    l2 * lpips <= rgbLoss l1 l2 mse lpips := by
  unfold rgbLoss
  have h := Int.add_le_add_right (Int.mul_nonneg h1 hm) (l2 * lpips)
  rw [Int.zero_add] at h
  exact h

theorem rgbLoss_zero_losses (l1 l2 : Int) : rgbLoss l1 l2 0 0 = 0 := by
  unfold rgbLoss
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem rgbLoss_zero_l1 (l2 mse lpips : Int) : rgbLoss 0 l2 mse lpips = l2 * lpips := by
  unfold rgbLoss
  rw [Int.zero_mul, Int.zero_add]

theorem rgbLoss_zero_l2 (l1 mse lpips : Int) : rgbLoss l1 0 mse lpips = l1 * mse := by
  unfold rgbLoss
  rw [Int.zero_mul, Int.add_zero]

theorem rgbLoss_mono {l1 l2 m1 m2 p1 p2 : Int}
    (hl1 : 0 <= l1) (hl2 : 0 <= l2) (hm : m1 <= m2) (hp : p1 <= p2) :
    rgbLoss l1 l2 m1 p1 <= rgbLoss l1 l2 m2 p2 := by
  unfold rgbLoss
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left hm hl1) (Int.mul_le_mul_of_nonneg_left hp hl2)

theorem rgbLoss_mono_weights {a1 a2 b1 b2 mse lpips : Int}
    (hm : 0 <= mse) (hp : 0 <= lpips) (ha : a1 <= a2) (hb : b1 <= b2) :
    rgbLoss a1 b1 mse lpips <= rgbLoss a2 b2 mse lpips := by
  unfold rgbLoss
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_right ha hm) (Int.mul_le_mul_of_nonneg_right hb hp)

theorem rgbLoss_scale (c l1 l2 mse lpips : Int) :
    rgbLoss l1 l2 (c * mse) (c * lpips) = c * rgbLoss l1 l2 mse lpips := by
  unfold rgbLoss
  rw [<- Int.mul_assoc l1 c mse, Int.mul_comm l1 c, Int.mul_assoc c l1 mse]
  rw [<- Int.mul_assoc l2 c lpips, Int.mul_comm l2 c, Int.mul_assoc c l2 lpips]
  rw [<- Int.mul_add c (l1 * mse) (l2 * lpips)]

theorem featDot2_comm (a1 a2 b1 b2 : Int) : featDot2 b1 b2 a1 a2 = featDot2 a1 a2 b1 b2 := by
  unfold featDot2
  rw [Int.mul_comm b1 a1, Int.mul_comm b2 a2]

theorem featDot2_self (a1 a2 : Int) : featDot2 a1 a2 a1 a2 = featNorm2 a1 a2 := rfl

theorem featNorm2_nonneg (a1 a2 : Int) : 0 <= featNorm2 a1 a2 :=
  Int.add_nonneg (vs_sq_nonneg a1) (vs_sq_nonneg a2)

theorem feat_lagrange_id (a1 a2 b1 b2 : Int) :
    featDot2 a1 a2 b1 b2 * featDot2 a1 a2 b1 b2 + featCross2 a1 a2 b1 b2 * featCross2 a1 a2 b1 b2 =
      featNorm2 a1 a2 * featNorm2 b1 b2 := by
  unfold featDot2 featCross2 featNorm2
  rw [Int.add_mul (a1 * b1) (a2 * b2) (a1 * b1 + a2 * b2)]
  rw [Int.mul_add (a1 * b1) (a1 * b1) (a2 * b2), Int.mul_add (a2 * b2) (a1 * b1) (a2 * b2)]
  have hs : forall x y : Int, (x - y) * (x - y) = (x * x + y * y) - 2 * (x * y) := by
    intro x y
    rw [Int.sub_mul x y (x - y), Int.mul_sub x x y, Int.mul_sub y x y, Int.mul_comm y x]
    rw [@Int.sub_eq_add_neg (x * x) (x * y), @Int.sub_eq_add_neg (x * y) (y * y)]
    rw [@Int.sub_eq_add_neg (x * x + -(x * y)) (x * y + -(y * y)), @Int.neg_add (x * y) (-(y * y)), Int.neg_neg]
    rw [Int.add_assoc (x * x) (-(x * y)) (-(x * y) + y * y), <- Int.add_assoc (-(x * y)) (-(x * y)) (y * y)]
    rw [Int.add_comm (-(x * y) + -(x * y)) (y * y), <- Int.add_assoc (x * x) (y * y) (-(x * y) + -(x * y))]
    rw [<- @Int.neg_add (x * y) (x * y), <- Int.two_mul (x * y), <- @Int.sub_eq_add_neg (x * x + y * y) (2 * (x * y))]
  rw [hs (a1 * b2) (a2 * b1)]
  rw [Int.add_mul (a1 * a1) (a2 * a2) (b1 * b1 + b2 * b2), Int.mul_add (a1 * a1) (b1 * b1) (b2 * b2), Int.mul_add (a2 * a2) (b1 * b1) (b2 * b2)]
  have hf : forall x y : Int, (x * y) * (x * y) = (x * x) * (y * y) := by
    intro x y
    rw [Int.mul_assoc x y (x * y), Int.mul_comm y (x * y), Int.mul_assoc x y y, <- Int.mul_assoc x x (y * y)]
  have hcr1 : (a1 * b1) * (a2 * b2) = a1 * a2 * (b1 * b2) := by
    rw [Int.mul_assoc a1 b1 (a2 * b2), Int.mul_comm b1 (a2 * b2), Int.mul_assoc a2 b2 b1, Int.mul_comm b2 b1]
    rw [<- Int.mul_assoc a1 a2 (b1 * b2)]
  have hcr2 : (a2 * b2) * (a1 * b1) = a1 * a2 * (b1 * b2) := by
    rw [Int.mul_comm (a2 * b2) (a1 * b1), hcr1]
  have hcr3 : (a1 * b2) * (a2 * b1) = a1 * a2 * (b1 * b2) := by
    rw [Int.mul_assoc a1 b2 (a2 * b1), Int.mul_comm b2 (a2 * b1), Int.mul_assoc a2 b1 b2, <- Int.mul_assoc a1 a2 (b1 * b2)]
  rw [hf a1 b1, hf a2 b2, hf a1 b2, hf a2 b1, hcr1, hcr2, hcr3]
  have ha : forall p1 p2 q1 q2 t : Int,
      ((p1 + t) + (t + q2)) + ((p2 + q1) - 2 * t) = (p1 + p2) + (q1 + q2) := by
    intro p1 p2 q1 q2 t
    rw [@Int.sub_eq_add_neg (p2 + q1) (2 * t), Int.two_mul t, @Int.neg_add t t]
    rw [<- Int.add_assoc (p1 + t) t q2, Int.add_assoc p1 t t]
    rw [Int.add_assoc p1 (t + t) q2, Int.add_comm (t + t) q2, <- Int.add_assoc p1 q2 (t + t)]
    rw [Int.add_assoc (p1 + q2) (t + t) (p2 + q1 + (-t + -t)), Int.add_comm (t + t) (p2 + q1 + (-t + -t))]
    rw [Int.add_assoc (p2 + q1) (-t + -t) (t + t), Int.add_assoc (-t) (-t) (t + t)]
    rw [<- Int.add_assoc (-t) t t, Int.add_left_neg, Int.zero_add, Int.add_left_neg, Int.add_zero]
    rw [Int.add_assoc p1 q2 (p2 + q1), Int.add_comm q2 (p2 + q1), Int.add_assoc p2 q1 q2, <- Int.add_assoc p1 p2 (q1 + q2)]
  exact ha (a1 * a1 * (b1 * b1)) (a1 * a1 * (b2 * b2)) (a2 * a2 * (b1 * b1)) (a2 * a2 * (b2 * b2)) (a1 * a2 * (b1 * b2))

theorem feat_cauchy_schwarz (a1 a2 b1 b2 : Int) :
    featDot2 a1 a2 b1 b2 * featDot2 a1 a2 b1 b2 <= featNorm2 a1 a2 * featNorm2 b1 b2 := by
  rw [<- feat_lagrange_id a1 a2 b1 b2]
  have h := Int.add_le_add_left (vs_sq_nonneg (featCross2 a1 a2 b1 b2)) (featDot2 a1 a2 b1 b2 * featDot2 a1 a2 b1 b2)
  rw [Int.add_zero] at h
  exact h

theorem feat_unit_dot_sq_le_one {a1 a2 b1 b2 : Int}
    (ha : featNorm2 a1 a2 = 1) (hb : featNorm2 b1 b2 = 1) :
    featDot2 a1 a2 b1 b2 * featDot2 a1 a2 b1 b2 <= 1 := by
  have h := feat_cauchy_schwarz a1 a2 b1 b2
  rw [ha, hb, Int.mul_one] at h
  exact h

theorem feat_unit_dot_le_one {a1 a2 b1 b2 : Int}
    (ha : featNorm2 a1 a2 = 1) (hb : featNorm2 b1 b2 = 1) :
    featDot2 a1 a2 b1 b2 <= 1 := by
  have hsq := feat_unit_dot_sq_le_one ha hb
  match Int.le_total (featDot2 a1 a2 b1 b2) 1 with
  | Or.inl h => exact h
  | Or.inr h =>
    have hpos : 0 <= featDot2 a1 a2 b1 b2 := Int.le_trans (by decide) h
    have hm := Int.mul_le_mul_of_nonneg_left h hpos
    rw [Int.mul_one] at hm
    exact Int.le_trans hm hsq

theorem feat_unit_dot_ge_neg_one {a1 a2 b1 b2 : Int}
    (ha : featNorm2 a1 a2 = 1) (hb : featNorm2 b1 b2 = 1) :
    -1 <= featDot2 a1 a2 b1 b2 := by
  have hbneg : featNorm2 (-b1) (-b2) = 1 := by
    unfold featNorm2
    rw [Int.neg_mul_neg, Int.neg_mul_neg]
    exact hb
  have hu := feat_unit_dot_le_one ha hbneg
  have hd : featDot2 a1 a2 (-b1) (-b2) = -featDot2 a1 a2 b1 b2 := by
    unfold featDot2
    rw [Int.mul_neg a1 b1, Int.mul_neg a2 b2, <- @Int.neg_add (a1 * b1) (a2 * b2)]
  rw [hd] at hu
  have hn := Int.neg_le_neg hu
  rw [Int.neg_neg] at hn
  exact hn

theorem featCross2_self (a1 a2 : Int) : featCross2 a1 a2 a1 a2 = 0 := by
  unfold featCross2
  rw [Int.mul_comm a2 a1, Int.sub_self]

theorem featDot2_scale_left (k a1 a2 b1 b2 : Int) :
    featDot2 (k * a1) (k * a2) b1 b2 = k * featDot2 a1 a2 b1 b2 := by
  unfold featDot2
  rw [Int.mul_assoc k a1 b1, Int.mul_assoc k a2 b2, <- Int.mul_add k (a1 * b1) (a2 * b2)]

end VoloSplatCosineLoss
