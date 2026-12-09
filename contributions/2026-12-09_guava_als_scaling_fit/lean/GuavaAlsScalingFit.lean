/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10961
  Li, Ganai & Pavone — GUAVA Log-Linear Modality Scaling & ALS Residual Orthogonality
  (20 theorems, Init-only).
-/

namespace GuavaAlsScalingFit

def scalePred (a g b k : Int) : Int := a + g * b * k

def alsRes (x y num den : Int) : Int := den * y - num * x

def alsLoss2 (x1 x2 y1 y2 g : Int) : Int :=
  (y1 - g * x1) * (y1 - g * x1) + (y2 - g * x2) * (y2 - g * x2)

theorem gv_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem scalePred_zero_budget (a g b : Int) : scalePred a g b 0 = a := by
  unfold scalePred
  rw [Int.mul_zero, Int.add_zero]

theorem scalePred_doubling_step (a g b k : Int) :
    scalePred a g b (k + 1) - scalePred a g b k = g * b := by
  unfold scalePred
  rw [Int.mul_add (g * b) k 1, Int.mul_one (g * b)]
  rw [<- Int.add_assoc a (g * b * k) (g * b), Int.add_comm (a + g * b * k) (g * b), Int.add_sub_cancel]

theorem scalePred_mono_k {a g b k1 k2 : Int} (hg : 0 <= g) (hb : 0 <= b) (hk : k1 <= k2) :
    scalePred a g b k1 <= scalePred a g b k2 := by
  unfold scalePred
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hk (Int.mul_nonneg hg hb)) a

theorem scalePred_mono_a {a1 a2 g b k : Int} (ha : a1 <= a2) :
    scalePred a1 g b k <= scalePred a2 g b k := by
  unfold scalePred
  exact Int.add_le_add_right ha (g * b * k)

theorem scalePred_mono_g {a g1 g2 b k : Int} (hb : 0 <= b) (hk : 0 <= k) (hg : g1 <= g2) :
    scalePred a g1 b k <= scalePred a g2 b k := by
  unfold scalePred
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_right hg hb) hk) a

theorem scalePred_swap_gb (a g b k : Int) : scalePred a b g k = scalePred a g b k := by
  unfold scalePred
  rw [Int.mul_comm b g]

theorem scalePred_shift_a (a d g b k : Int) :
    scalePred (a + d) g b k = scalePred a g b k + d := by
  unfold scalePred
  rw [Int.add_assoc a d (g * b * k), Int.add_comm d (g * b * k), <- Int.add_assoc a (g * b * k) d]

theorem alsLoss2_nonneg (x1 x2 y1 y2 g : Int) : 0 <= alsLoss2 x1 x2 y1 y2 g := by
  unfold alsLoss2
  exact Int.add_nonneg (gv_sq_nonneg _) (gv_sq_nonneg _)

theorem alsLoss2_exact_fit (x1 x2 g : Int) : alsLoss2 x1 x2 (g * x1) (g * x2) g = 0 := by
  unfold alsLoss2
  rw [Int.sub_self, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem alsLoss2_zero_g (x1 x2 y1 y2 : Int) :
    alsLoss2 x1 x2 y1 y2 0 = y1 * y1 + y2 * y2 := by
  unfold alsLoss2
  rw [Int.zero_mul, Int.zero_mul, Int.sub_zero, Int.sub_zero]

theorem alsLoss2_symm (x1 x2 y1 y2 g : Int) :
    alsLoss2 x2 x1 y2 y1 g = alsLoss2 x1 x2 y1 y2 g := by
  unfold alsLoss2
  exact Int.add_comm ((y2 - g * x2) * (y2 - g * x2)) ((y1 - g * x1) * (y1 - g * x1))

theorem alsLoss2_scale (c x1 x2 y1 y2 g : Int) :
    alsLoss2 x1 x2 (c * y1) (c * y2) (c * g) = c * c * alsLoss2 x1 x2 y1 y2 g := by
  unfold alsLoss2
  have hf : forall y x : Int, (c * y - c * g * x) * (c * y - c * g * x) = c * c * ((y - g * x) * (y - g * x)) := by
    intro y x
    rw [Int.mul_assoc c g x, <- Int.mul_sub c y (g * x)]
    rw [Int.mul_assoc c (y - g * x) _, Int.mul_comm (y - g * x) (c * _), Int.mul_assoc c _ _, <- Int.mul_assoc c c _]
  rw [hf y1 x1, hf y2 x2, <- Int.mul_add (c * c) _ _]

theorem alsLoss2_ge_first (x1 x2 y1 y2 g : Int) :
    (y1 - g * x1) * (y1 - g * x1) <= alsLoss2 x1 x2 y1 y2 g := by
  unfold alsLoss2
  have h := Int.add_le_add_left (gv_sq_nonneg (y2 - g * x2)) ((y1 - g * x1) * (y1 - g * x1))
  rw [Int.add_zero] at h
  exact h

theorem alsLoss2_ge_second (x1 x2 y1 y2 g : Int) :
    (y2 - g * x2) * (y2 - g * x2) <= alsLoss2 x1 x2 y1 y2 g := by
  unfold alsLoss2
  have h := Int.add_le_add_right (gv_sq_nonneg (y1 - g * x1)) ((y2 - g * x2) * (y2 - g * x2))
  rw [Int.zero_add] at h
  exact h

theorem alsNormal_ortho2 (x1 x2 y1 y2 : Int) :
    let den := x1 * x1 + x2 * x2
    let num := x1 * y1 + x2 * y2
    x1 * alsRes x1 y1 num den + x2 * alsRes x2 y2 num den = 0 := by
  intro den num
  unfold alsRes
  rw [Int.mul_sub x1 (den * y1) (num * x1), Int.mul_sub x2 (den * y2) (num * x2)]
  have h4 : forall a b c d : Int, (a - b) + (c - d) = (a + c) - (b + d) := by
    intro a b c d
    rw [@Int.sub_eq_add_neg a b, @Int.sub_eq_add_neg c d, @Int.sub_eq_add_neg (a + c) (b + d)]
    rw [@Int.neg_add b d, Int.add_assoc a (-b) (c + -d), Int.add_comm (-b) (c + -d)]
    rw [Int.add_assoc c (-d) (-b), Int.add_comm (-d) (-b), <- Int.add_assoc a c (-b + -d)]
  rw [h4 (x1 * (den * y1)) (x1 * (num * x1)) (x2 * (den * y2)) (x2 * (num * x2))]
  have hL : x1 * (den * y1) + x2 * (den * y2) = den * (x1 * y1 + x2 * y2) := by
    rw [<- Int.mul_assoc x1 den y1, Int.mul_comm x1 den, Int.mul_assoc den x1 y1]
    rw [<- Int.mul_assoc x2 den y2, Int.mul_comm x2 den, Int.mul_assoc den x2 y2]
    rw [<- Int.mul_add den (x1 * y1) (x2 * y2)]
  have hR : x1 * (num * x1) + x2 * (num * x2) = num * (x1 * x1 + x2 * x2) := by
    rw [<- Int.mul_assoc x1 num x1, Int.mul_comm x1 num, Int.mul_assoc num x1 x1]
    rw [<- Int.mul_assoc x2 num x2, Int.mul_comm x2 num, Int.mul_assoc num x2 x2]
    rw [<- Int.mul_add num (x1 * x1) (x2 * x2)]
  rw [hL, hR]
  have hdn : num * (x1 * x1 + x2 * x2) = num * den := rfl
  have hnd : den * (x1 * y1 + x2 * y2) = den * num := rfl
  rw [hdn, hnd, Int.mul_comm den num, Int.sub_self]

theorem alsRes_zero_x (y num den : Int) : alsRes 0 y num den = den * y := by
  unfold alsRes
  rw [Int.mul_zero, Int.sub_zero]

theorem alsRes_scale_y (k x y num den : Int) :
    alsRes x (k * y) (k * num) den = k * alsRes x y num den := by
  unfold alsRes
  rw [<- Int.mul_assoc den k y, Int.mul_comm den k, Int.mul_assoc k den y]
  rw [Int.mul_assoc k num x, <- Int.mul_sub k (den * y) (num * x)]

theorem alsLoss2_even_g (x1 x2 y1 y2 g : Int) :
    alsLoss2 (-x1) (-x2) y1 y2 (-g) = alsLoss2 x1 x2 y1 y2 g := by
  unfold alsLoss2
  rw [Int.neg_mul_neg g x1, Int.neg_mul_neg g x2]

theorem scalePred_neg_g (a g b k : Int) : scalePred a (-g) (-b) k = scalePred a g b k := by
  unfold scalePred
  rw [Int.neg_mul_neg g b]

end GuavaAlsScalingFit
