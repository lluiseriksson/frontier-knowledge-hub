/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11048
  Chen et al. — Contrastive Influence Score Bilinearity & Cauchy Bound
  (20 theorems, Init-only).
-/

namespace ContrastiveInfluenceCosine

def infDot (g1 g2 q1 q2 : Int) : Int := g1 * q1 + g2 * q2

def infNorm (x1 x2 : Int) : Int := x1 * x1 + x2 * x2

def infWedge (g1 g2 q1 q2 : Int) : Int := g1 * q2 - g2 * q1

theorem inf_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem infDot_symm (g1 g2 q1 q2 : Int) : infDot q1 q2 g1 g2 = infDot g1 g2 q1 q2 := by
  unfold infDot
  rw [Int.mul_comm q1 g1, Int.mul_comm q2 g2]

theorem infDot_diag (x1 x2 : Int) : infDot x1 x2 x1 x2 = infNorm x1 x2 := rfl

theorem infNorm_nonneg (x1 x2 : Int) : 0 <= infNorm x1 x2 :=
  Int.add_nonneg (inf_sq_nonneg x1) (inf_sq_nonneg x2)

theorem infDot_sub_q (g1 g2 qp1 qp2 qm1 qm2 : Int) :
    infDot g1 g2 (qp1 - qm1) (qp2 - qm2) = infDot g1 g2 qp1 qp2 - infDot g1 g2 qm1 qm2 := by
  unfold infDot
  rw [Int.mul_sub g1 qp1 qm1, Int.mul_sub g2 qp2 qm2]
  rw [@Int.sub_eq_add_neg (g1 * qp1) (g1 * qm1), @Int.sub_eq_add_neg (g2 * qp2) (g2 * qm2)]
  rw [Int.add_assoc (g1 * qp1) (-(g1 * qm1)) (g2 * qp2 + -(g2 * qm2))]
  rw [Int.add_comm (-(g1 * qm1)) (g2 * qp2 + -(g2 * qm2))]
  rw [Int.add_assoc (g2 * qp2) (-(g2 * qm2)) (-(g1 * qm1)), Int.add_comm (-(g2 * qm2)) (-(g1 * qm1))]
  rw [<- Int.add_assoc (g1 * qp1) (g2 * qp2) (-(g1 * qm1) + -(g2 * qm2))]
  rw [<- @Int.neg_add (g1 * qm1) (g2 * qm2), <- @Int.sub_eq_add_neg (g1 * qp1 + g2 * qp2) (g1 * qm1 + g2 * qm2)]

theorem infDot_add_q (g1 g2 qp1 qp2 qm1 qm2 : Int) :
    infDot g1 g2 (qp1 + qm1) (qp2 + qm2) = infDot g1 g2 qp1 qp2 + infDot g1 g2 qm1 qm2 := by
  unfold infDot
  rw [Int.mul_add g1 qp1 qm1, Int.mul_add g2 qp2 qm2]
  rw [Int.add_assoc (g1 * qp1) (g1 * qm1) (g2 * qp2 + g2 * qm2)]
  rw [Int.add_comm (g1 * qm1) (g2 * qp2 + g2 * qm2)]
  rw [Int.add_assoc (g2 * qp2) (g2 * qm2) (g1 * qm1), Int.add_comm (g2 * qm2) (g1 * qm1)]
  rw [<- Int.add_assoc (g1 * qp1) (g2 * qp2) (g1 * qm1 + g2 * qm2)]

theorem infDot_scale_g (c g1 g2 q1 q2 : Int) :
    infDot (c * g1) (c * g2) q1 q2 = c * infDot g1 g2 q1 q2 := by
  unfold infDot
  rw [Int.mul_assoc c g1 q1, Int.mul_assoc c g2 q2, <- Int.mul_add c (g1 * q1) (g2 * q2)]

theorem infDot_scale_q (c g1 g2 q1 q2 : Int) :
    infDot g1 g2 (c * q1) (c * q2) = c * infDot g1 g2 q1 q2 := by
  rw [infDot_symm, infDot_scale_g, infDot_symm]

theorem infDot_neg_q (g1 g2 q1 q2 : Int) : infDot g1 g2 (-q1) (-q2) = -(infDot g1 g2 q1 q2) := by
  unfold infDot
  rw [Int.mul_neg g1 q1, Int.mul_neg g2 q2, <- @Int.neg_add (g1 * q1) (g2 * q2)]

theorem infDot_zero_g (q1 q2 : Int) : infDot 0 0 q1 q2 = 0 := by
  unfold infDot
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero]

theorem infDot_zero_q (g1 g2 : Int) : infDot g1 g2 0 0 = 0 := by
  unfold infDot
  rw [Int.mul_zero, Int.mul_zero, Int.add_zero]

theorem inf_sqAdd_expand (a b : Int) : (a + b) * (a + b) = a * a + b * b + 2 * (a * b) := by
  rw [Int.add_mul a b (a + b), Int.mul_add a a b, Int.mul_add b a b, Int.mul_comm b a]
  rw [Int.add_assoc (a * a) (a * b) (a * b + b * b), <- Int.add_assoc (a * b) (a * b) (b * b)]
  rw [Int.add_comm (a * b + a * b) (b * b), <- Int.add_assoc (a * a) (b * b) (a * b + a * b)]
  rw [<- Int.two_mul (a * b)]

theorem inf_sqSub_expand (a b : Int) : (a - b) * (a - b) = (a * a + b * b) - 2 * (a * b) := by
  rw [Int.sub_mul a b (a - b), Int.mul_sub a a b, Int.mul_sub b a b, Int.mul_comm b a]
  rw [@Int.sub_eq_add_neg (a * a) (a * b), @Int.sub_eq_add_neg (a * b) (b * b)]
  rw [@Int.sub_eq_add_neg (a * a + -(a * b)) (a * b + -(b * b)), @Int.neg_add (a * b) (-(b * b)), Int.neg_neg]
  rw [Int.add_assoc (a * a) (-(a * b)) (-(a * b) + b * b), <- Int.add_assoc (-(a * b)) (-(a * b)) (b * b)]
  rw [Int.add_comm (-(a * b) + -(a * b)) (b * b), <- Int.add_assoc (a * a) (b * b) (-(a * b) + -(a * b))]
  rw [<- @Int.neg_add (a * b) (a * b), <- Int.two_mul (a * b), <- @Int.sub_eq_add_neg (a * a + b * b) (2 * (a * b))]

theorem inf_lagrange (g1 g2 q1 q2 : Int) :
    infDot g1 g2 q1 q2 * infDot g1 g2 q1 q2 + infWedge g1 g2 q1 q2 * infWedge g1 g2 q1 q2 =
      infNorm g1 g2 * infNorm q1 q2 := by
  unfold infDot infWedge infNorm
  have hc : (g1 * q1) * (g2 * q2) = (g1 * q2) * (g2 * q1) := by
    have h1 : (g1 * q1) * (g2 * q2) = g1 * (g2 * (q1 * q2)) := by
      rw [Int.mul_assoc g1 q1 (g2 * q2), Int.mul_comm q1 (g2 * q2), Int.mul_assoc g2 q2 q1, Int.mul_comm q2 q1]
    have h2 : (g1 * q2) * (g2 * q1) = g1 * (g2 * (q1 * q2)) := by
      rw [Int.mul_assoc g1 q2 (g2 * q1), Int.mul_comm q2 (g2 * q1), Int.mul_assoc g2 q1 q2]
    rw [h1, h2]
  rw [inf_sqAdd_expand (g1 * q1) (g2 * q2), inf_sqSub_expand (g1 * q2) (g2 * q1), hc]
  rw [Int.add_assoc ((g1 * q1) * (g1 * q1) + (g2 * q2) * (g2 * q2)) (2 * ((g1 * q2) * (g2 * q1))) _]
  rw [@Int.sub_eq_add_neg ((g1 * q2) * (g1 * q2) + (g2 * q1) * (g2 * q1)) (2 * ((g1 * q2) * (g2 * q1)))]
  rw [Int.add_comm ((g1 * q2) * (g1 * q2) + (g2 * q1) * (g2 * q1)) (-(2 * ((g1 * q2) * (g2 * q1))))]
  rw [<- Int.add_assoc (2 * ((g1 * q2) * (g2 * q1))) (-(2 * ((g1 * q2) * (g2 * q1)))) _]
  rw [Int.add_right_neg, Int.zero_add]
  have hsq : forall x y : Int, (x * y) * (x * y) = (x * x) * (y * y) := by
    intro x y
    rw [Int.mul_assoc x y (x * y), Int.mul_comm y (x * y), Int.mul_assoc x y y, <- Int.mul_assoc x x (y * y)]
  rw [hsq g1 q1, hsq g2 q2, hsq g1 q2, hsq g2 q1]
  rw [Int.add_assoc ((g1 * g1) * (q1 * q1)) ((g2 * g2) * (q2 * q2)) ((g1 * g1) * (q2 * q2) + (g2 * g2) * (q1 * q1))]
  rw [Int.add_comm ((g2 * g2) * (q2 * q2)) ((g1 * g1) * (q2 * q2) + (g2 * g2) * (q1 * q1))]
  rw [Int.add_assoc ((g1 * g1) * (q2 * q2)) ((g2 * g2) * (q1 * q1)) ((g2 * g2) * (q2 * q2))]
  rw [<- Int.add_assoc ((g1 * g1) * (q1 * q1)) ((g1 * g1) * (q2 * q2)) ((g2 * g2) * (q1 * q1) + (g2 * g2) * (q2 * q2))]
  rw [<- Int.mul_add (g1 * g1) (q1 * q1) (q2 * q2), <- Int.mul_add (g2 * g2) (q1 * q1) (q2 * q2)]
  rw [<- Int.add_mul (g1 * g1) (g2 * g2) (q1 * q1 + q2 * q2)]

theorem inf_cauchy_schwarz (g1 g2 q1 q2 : Int) :
    infDot g1 g2 q1 q2 * infDot g1 g2 q1 q2 <= infNorm g1 g2 * infNorm q1 q2 := by
  rw [<- inf_lagrange g1 g2 q1 q2]
  have h := Int.add_le_add_left (inf_sq_nonneg (infWedge g1 g2 q1 q2)) (infDot g1 g2 q1 q2 * infDot g1 g2 q1 q2)
  rw [Int.add_zero] at h
  exact h

theorem infDot_collinear (g1 g2 : Int) : infDot g1 g2 g1 g2 * infDot g1 g2 g1 g2 = infNorm g1 g2 * infNorm g1 g2 := by
  rw [infDot_diag]

theorem infWedge_diag (x1 x2 : Int) : infWedge x1 x2 x1 x2 = 0 := by
  unfold infWedge
  rw [Int.mul_comm x2 x1]
  exact Int.sub_self (x1 * x2)

theorem infNorm_scale (c x1 x2 : Int) : infNorm (c * x1) (c * x2) = c * c * infNorm x1 x2 := by
  unfold infNorm
  have hk : forall z : Int, (c * z) * (c * z) = c * c * (z * z) := by
    intro z
    rw [Int.mul_assoc c z (c * z), Int.mul_comm z (c * z), Int.mul_assoc c z z, <- Int.mul_assoc c c (z * z)]
  rw [hk x1, hk x2, <- Int.mul_add (c * c) (x1 * x1) (x2 * x2)]

theorem infNorm_even (x1 x2 : Int) : infNorm (-x1) (-x2) = infNorm x1 x2 := by
  unfold infNorm
  rw [Int.neg_mul_neg x1 x1, Int.neg_mul_neg x2 x2]

theorem inf_grpo_reverse_pair (g1 g2 qp1 qp2 qm1 qm2 : Int) :
    infDot g1 g2 (qm1 - qp1) (qm2 - qp2) = -(infDot g1 g2 (qp1 - qm1) (qp2 - qm2)) := by
  rw [infDot_sub_q, infDot_sub_q, @Int.neg_sub (infDot g1 g2 qp1 qp2) (infDot g1 g2 qm1 qm2)]

end ContrastiveInfluenceCosine
