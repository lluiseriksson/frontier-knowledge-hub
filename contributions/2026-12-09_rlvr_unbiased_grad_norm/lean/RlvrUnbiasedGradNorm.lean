/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11064
  Xia et al. — RLVR Unbiased Cross-Batch Gradient Inner-Product Estimator
  (20 theorems, Init-only).
-/

namespace RlvrUnbiasedGradNorm

def gradSumSq3 (g1 g2 g3 : Int) : Int := (g1 + g2 + g3) * (g1 + g2 + g3)

def gradIndivSq3 (g1 g2 g3 : Int) : Int := g1 * g1 + g2 * g2 + g3 * g3

def gradCross3 (g1 g2 g3 : Int) : Int := 2 * (g1 * g2 + g2 * g3 + g1 * g3)

def uBiasGap2 (g1 g2 : Int) : Int := (g1 - g2) * (g1 - g2)

theorem rlvr_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem grad_sqAdd_expand (a b : Int) : (a + b) * (a + b) = a * a + b * b + 2 * (a * b) := by
  rw [Int.add_mul a b (a + b), Int.mul_add a a b, Int.mul_add b a b, Int.mul_comm b a]
  rw [Int.add_assoc (a * a) (a * b) (a * b + b * b), <- Int.add_assoc (a * b) (a * b) (b * b)]
  rw [Int.add_comm (a * b + a * b) (b * b), <- Int.add_assoc (a * a) (b * b) (a * b + a * b)]
  rw [<- Int.two_mul (a * b)]

theorem gradSumSq3_decomp (g1 g2 g3 : Int) :
    gradSumSq3 g1 g2 g3 = gradIndivSq3 g1 g2 g3 + gradCross3 g1 g2 g3 := by
  unfold gradSumSq3 gradIndivSq3 gradCross3
  rw [grad_sqAdd_expand (g1 + g2) g3, grad_sqAdd_expand g1 g2]
  rw [Int.add_mul g1 g2 g3, Int.mul_add 2 (g1 * g3) (g2 * g3)]
  rw [Int.add_assoc (g1 * g1 + g2 * g2) (2 * (g1 * g2)) (g3 * g3)]
  rw [Int.add_comm (2 * (g1 * g2)) (g3 * g3), <- Int.add_assoc (g1 * g1 + g2 * g2) (g3 * g3) (2 * (g1 * g2))]
  rw [Int.add_assoc (g1 * g1 + g2 * g2 + g3 * g3) (2 * (g1 * g2)) (2 * (g1 * g3) + 2 * (g2 * g3))]
  rw [<- Int.mul_add 2 (g1 * g3) (g2 * g3), Int.add_comm (g1 * g3) (g2 * g3)]
  rw [<- Int.mul_add 2 (g1 * g2) (g2 * g3 + g1 * g3), <- Int.add_assoc (g1 * g2) (g2 * g3) (g1 * g3)]

theorem gradCross3_eq_diff (g1 g2 g3 : Int) :
    gradCross3 g1 g2 g3 = gradSumSq3 g1 g2 g3 - gradIndivSq3 g1 g2 g3 := by
  rw [gradSumSq3_decomp, Int.add_comm (gradIndivSq3 g1 g2 g3) (gradCross3 g1 g2 g3), Int.add_sub_cancel]

theorem gradSumSq3_nonneg (g1 g2 g3 : Int) : 0 <= gradSumSq3 g1 g2 g3 :=
  rlvr_sq_nonneg (g1 + g2 + g3)

theorem gradIndivSq3_nonneg (g1 g2 g3 : Int) : 0 <= gradIndivSq3 g1 g2 g3 :=
  Int.add_nonneg (Int.add_nonneg (rlvr_sq_nonneg g1) (rlvr_sq_nonneg g2)) (rlvr_sq_nonneg g3)

theorem gradCross3_ge_neg_indiv (g1 g2 g3 : Int) :
    -(gradIndivSq3 g1 g2 g3) <= gradCross3 g1 g2 g3 := by
  rw [gradCross3_eq_diff]
  have h := Int.sub_le_sub_right (gradSumSq3_nonneg g1 g2 g3) (gradIndivSq3 g1 g2 g3)
  rw [Int.zero_sub] at h
  exact h

theorem gradCross3_const (g : Int) : gradCross3 g g g = 6 * (g * g) := by
  unfold gradCross3
  have ht : (3 : Int) = 1 + 1 + 1 := rfl
  have h3 : g * g + g * g + g * g = 3 * (g * g) := by
    rw [ht, Int.add_mul (1 + 1) 1 (g * g), Int.add_mul 1 1 (g * g), Int.one_mul]
  rw [h3, <- Int.mul_assoc 2 3 (g * g)]
  rfl

theorem gradSumSq3_const (g : Int) : gradSumSq3 g g g = 9 * (g * g) := by
  unfold gradSumSq3
  have ht : (3 : Int) = 1 + 1 + 1 := rfl
  have h3 : g + g + g = 3 * g := by
    rw [ht, Int.add_mul (1 + 1) 1 g, Int.add_mul 1 1 g, Int.one_mul]
  rw [h3, Int.mul_assoc 3 g (3 * g), Int.mul_comm g (3 * g), Int.mul_assoc 3 g g, <- Int.mul_assoc 3 3 (g * g)]
  rfl

theorem gradIndivSq3_const (g : Int) : gradIndivSq3 g g g = 3 * (g * g) := by
  unfold gradIndivSq3
  have ht : (3 : Int) = 1 + 1 + 1 := rfl
  rw [ht, Int.add_mul (1 + 1) 1 (g * g), Int.add_mul 1 1 (g * g), Int.one_mul]

theorem gradSumSq3_zero_cross {g1 g2 g3 : Int} (hc : gradCross3 g1 g2 g3 = 0) :
    gradSumSq3 g1 g2 g3 = gradIndivSq3 g1 g2 g3 := by
  rw [gradSumSq3_decomp, hc, Int.add_zero]

theorem gradCross3_even (g1 g2 g3 : Int) : gradCross3 (-g1) (-g2) (-g3) = gradCross3 g1 g2 g3 := by
  unfold gradCross3
  rw [Int.neg_mul_neg g1 g2, Int.neg_mul_neg g2 g3, Int.neg_mul_neg g1 g3]

theorem gradIndivSq3_even (g1 g2 g3 : Int) : gradIndivSq3 (-g1) (-g2) (-g3) = gradIndivSq3 g1 g2 g3 := by
  unfold gradIndivSq3
  rw [Int.neg_mul_neg g1 g1, Int.neg_mul_neg g2 g2, Int.neg_mul_neg g3 g3]

theorem gradSumSq3_scale (c g1 g2 g3 : Int) :
    gradSumSq3 (c * g1) (c * g2) (c * g3) = c * c * gradSumSq3 g1 g2 g3 := by
  unfold gradSumSq3
  rw [<- Int.mul_add c g1 g2, <- Int.mul_add c (g1 + g2) g3]
  rw [Int.mul_assoc c (g1 + g2 + g3) (c * (g1 + g2 + g3)), Int.mul_comm (g1 + g2 + g3) (c * (g1 + g2 + g3))]
  rw [Int.mul_assoc c (g1 + g2 + g3) (g1 + g2 + g3), <- Int.mul_assoc c c _]

theorem gradCross3_scale (c g1 g2 g3 : Int) :
    gradCross3 (c * g1) (c * g2) (c * g3) = c * c * gradCross3 g1 g2 g3 := by
  unfold gradCross3
  have hk : forall a b : Int, (c * a) * (c * b) = c * c * (a * b) := by
    intro a b
    rw [Int.mul_assoc c a (c * b), Int.mul_comm a (c * b), Int.mul_assoc c b a, Int.mul_comm b a, <- Int.mul_assoc c c (a * b)]
  rw [hk g1 g2, hk g2 g3, hk g1 g3]
  rw [<- Int.mul_add (c * c) (g1 * g2) (g2 * g3), <- Int.mul_add (c * c) (g1 * g2 + g2 * g3) (g1 * g3)]
  rw [<- Int.mul_assoc 2 (c * c) _, Int.mul_comm 2 (c * c), Int.mul_assoc (c * c) 2 _]

theorem uBiasGap2_nonneg (g1 g2 : Int) : 0 <= uBiasGap2 g1 g2 :=
  rlvr_sq_nonneg (g1 - g2)

theorem uBiasGap2_zero_of_eq (g : Int) : uBiasGap2 g g = 0 := by
  unfold uBiasGap2
  rw [Int.sub_self, Int.mul_zero]

theorem uBiasGap2_symm (g1 g2 : Int) : uBiasGap2 g2 g1 = uBiasGap2 g1 g2 := by
  unfold uBiasGap2
  rw [<- Int.neg_mul_neg (g2 - g1) (g2 - g1), @Int.neg_sub g2 g1]

theorem gradCross2_le_indiv (g1 g2 : Int) : 2 * (g1 * g2) <= g1 * g1 + g2 * g2 := by
  have hs := uBiasGap2_nonneg g1 g2
  unfold uBiasGap2 at hs
  have hexp : (g1 - g2) * (g1 - g2) = (g1 * g1 + g2 * g2) - 2 * (g1 * g2) := by
    rw [Int.sub_mul g1 g2 (g1 - g2), Int.mul_sub g1 g1 g2, Int.mul_sub g2 g1 g2, Int.mul_comm g2 g1]
    rw [@Int.sub_eq_add_neg (g1 * g1) (g1 * g2), @Int.sub_eq_add_neg (g1 * g2) (g2 * g2)]
    rw [@Int.sub_eq_add_neg (g1 * g1 + -(g1 * g2)) (g1 * g2 + -(g2 * g2)), @Int.neg_add (g1 * g2) (-(g2 * g2)), Int.neg_neg]
    rw [Int.add_assoc (g1 * g1) (-(g1 * g2)) (-(g1 * g2) + g2 * g2), <- Int.add_assoc (-(g1 * g2)) (-(g1 * g2)) (g2 * g2)]
    rw [Int.add_comm (-(g1 * g2) + -(g1 * g2)) (g2 * g2), <- Int.add_assoc (g1 * g1) (g2 * g2) (-(g1 * g2) + -(g1 * g2))]
    rw [<- @Int.neg_add (g1 * g2) (g1 * g2), <- Int.two_mul (g1 * g2), <- @Int.sub_eq_add_neg (g1 * g1 + g2 * g2) (2 * (g1 * g2))]
  rw [hexp] at hs
  exact Int.le_of_sub_nonneg hs

theorem gradCross3_le_two_indiv (g1 g2 g3 : Int) :
    gradCross3 g1 g2 g3 <= 2 * gradIndivSq3 g1 g2 g3 := by
  have h12 := gradCross2_le_indiv g1 g2
  have h23 := gradCross2_le_indiv g2 g3
  have h13 := gradCross2_le_indiv g1 g3
  have hs := Int.add_le_add (Int.add_le_add h12 h23) h13
  unfold gradCross3 gradIndivSq3
  rw [Int.mul_add 2 (g1 * g2 + g2 * g3) (g1 * g3), Int.mul_add 2 (g1 * g2) (g2 * g3)]
  have hR : (g1 * g1 + g2 * g2) + (g2 * g2 + g3 * g3) + (g1 * g1 + g3 * g3) =
      2 * (g1 * g1 + g2 * g2 + g3 * g3) := by
    rw [Int.two_mul (g1 * g1 + g2 * g2 + g3 * g3)]
    rw [Int.add_comm (g2 * g2) (g3 * g3), <- Int.add_assoc (g1 * g1 + g2 * g2) (g3 * g3) (g2 * g2)]
    rw [Int.add_assoc (g1 * g1 + g2 * g2 + g3 * g3) (g2 * g2) (g1 * g1 + g3 * g3)]
    rw [<- Int.add_assoc (g2 * g2) (g1 * g1) (g3 * g3), Int.add_comm (g2 * g2) (g1 * g1)]
  rw [<- hR]
  exact hs

end RlvrUnbiasedGradNorm
