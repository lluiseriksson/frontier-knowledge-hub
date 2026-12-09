/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10989
  Yang & Cao — Prior-Informed Multimodal Design Residual Flow & Alignment Loss
  (20 theorems, Init-only).
-/

namespace PriorFlowResidualLoss

def zRes (z zPrior : Int) : Int := z - zPrior

def fmSq (v z zPrior z0 : Int) : Int :=
  (v - (zRes z zPrior - z0)) * (v - (zRes z zPrior - z0))

def totalLoss (lRec lKl lAlign gam lam : Int) : Int :=
  lRec + gam * lKl + lam * lAlign

theorem pf_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem zRes_reconstruct (z zPrior : Int) : zRes z zPrior + zPrior = z := by
  unfold zRes
  exact Int.sub_add_cancel z zPrior

theorem zRes_zero_prior (z : Int) : zRes z 0 = z := Int.sub_zero z

theorem zRes_exact_prior (z : Int) : zRes z z = 0 := Int.sub_self z

theorem zRes_add_shift (z zPrior d : Int) : zRes (z + d) (zPrior + d) = zRes z zPrior := by
  unfold zRes
  rw [@Int.sub_eq_add_neg (z + d) (zPrior + d), @Int.neg_add zPrior d]
  rw [Int.add_assoc z d (-zPrior + -d), Int.add_comm d (-zPrior + -d)]
  rw [Int.add_assoc (-zPrior) (-d) d, Int.add_left_neg, Int.add_zero]
  rw [<- @Int.sub_eq_add_neg z zPrior]

theorem zRes_neg (z zPrior : Int) : zRes (-z) (-zPrior) = -zRes z zPrior := by
  unfold zRes
  rw [@Int.sub_eq_add_neg (-z) (-zPrior), Int.neg_neg]
  rw [@Int.sub_eq_add_neg z zPrior, @Int.neg_add z (-zPrior), Int.neg_neg]

theorem zRes_scale (k z zPrior : Int) : zRes (k * z) (k * zPrior) = k * zRes z zPrior := by
  unfold zRes
  exact (Int.mul_sub k z zPrior).symm

theorem fmSq_nonneg (v z zPrior z0 : Int) : 0 <= fmSq v z zPrior z0 := by
  unfold fmSq
  exact pf_sq_nonneg _

theorem fmSq_zero_opt (z zPrior z0 : Int) : fmSq (zRes z zPrior - z0) z zPrior z0 = 0 := by
  unfold fmSq
  rw [Int.sub_self, Int.mul_zero]

theorem fmSq_zero_prior (v z z0 : Int) : fmSq v z 0 z0 = (v - (z - z0)) * (v - (z - z0)) := by
  unfold fmSq
  rw [zRes_zero_prior]

theorem fmSq_exact_prior (v z z0 : Int) : fmSq v z z z0 = (v + z0) * (v + z0) := by
  unfold fmSq
  rw [zRes_exact_prior, Int.zero_sub, @Int.sub_eq_add_neg v (-z0), Int.neg_neg]

theorem totalLoss_nonneg {lRec lKl lAlign gam lam : Int}
    (hr : 0 <= lRec) (hk : 0 <= lKl) (ha : 0 <= lAlign) (hg : 0 <= gam) (hl : 0 <= lam) :
    0 <= totalLoss lRec lKl lAlign gam lam := by
  unfold totalLoss
  exact Int.add_nonneg (Int.add_nonneg hr (Int.mul_nonneg hg hk)) (Int.mul_nonneg hl ha)

theorem totalLoss_ge_rec {lRec lKl lAlign gam lam : Int}
    (hk : 0 <= lKl) (ha : 0 <= lAlign) (hg : 0 <= gam) (hl : 0 <= lam) :
    lRec <= totalLoss lRec lKl lAlign gam lam := by
  unfold totalLoss
  have h1 := Int.add_le_add_left (Int.mul_nonneg hg hk) lRec
  rw [Int.add_zero] at h1
  have h2 := Int.add_le_add_left (Int.mul_nonneg hl ha) (lRec + gam * lKl)
  rw [Int.add_zero] at h2
  exact Int.le_trans h1 h2

theorem totalLoss_ge_kl {lRec lKl lAlign gam lam : Int}
    (hr : 0 <= lRec) (ha : 0 <= lAlign) (hl : 0 <= lam) :
    gam * lKl <= totalLoss lRec lKl lAlign gam lam := by
  unfold totalLoss
  have h1 := Int.add_le_add_right hr (gam * lKl)
  rw [Int.zero_add] at h1
  have h2 := Int.add_le_add_left (Int.mul_nonneg hl ha) (lRec + gam * lKl)
  rw [Int.add_zero] at h2
  exact Int.le_trans h1 h2

theorem totalLoss_ge_align {lRec lKl lAlign gam lam : Int}
    (hr : 0 <= lRec) (hk : 0 <= lKl) (hg : 0 <= gam) :
    lam * lAlign <= totalLoss lRec lKl lAlign gam lam := by
  unfold totalLoss
  have h1 := Int.add_nonneg hr (Int.mul_nonneg hg hk)
  have h2 := Int.add_le_add_right h1 (lam * lAlign)
  rw [Int.zero_add] at h2
  exact h2

theorem totalLoss_zero_weights (lRec lKl lAlign : Int) :
    totalLoss lRec lKl lAlign 0 0 = lRec := by
  unfold totalLoss
  rw [Int.zero_mul, Int.zero_mul, Int.add_zero, Int.add_zero]

theorem totalLoss_mono_losses {r1 r2 k1 k2 a1 a2 gam lam : Int}
    (hr : r1 <= r2) (hk : k1 <= k2) (ha : a1 <= a2) (hg : 0 <= gam) (hl : 0 <= lam) :
    totalLoss r1 k1 a1 gam lam <= totalLoss r2 k2 a2 gam lam := by
  unfold totalLoss
  exact Int.add_le_add (Int.add_le_add hr (Int.mul_le_mul_of_nonneg_left hk hg))
    (Int.mul_le_mul_of_nonneg_left ha hl)

theorem totalLoss_mono_weights {lRec lKl lAlign g1 g2 l1 l2 : Int}
    (hk : 0 <= lKl) (ha : 0 <= lAlign) (hg : g1 <= g2) (hl : l1 <= l2) :
    totalLoss lRec lKl lAlign g1 l1 <= totalLoss lRec lKl lAlign g2 l2 := by
  unfold totalLoss
  exact Int.add_le_add (Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hg hk) lRec)
    (Int.mul_le_mul_of_nonneg_right hl ha)

theorem totalLoss_scale_losses (c lRec lKl lAlign gam lam : Int) :
    totalLoss (c * lRec) (c * lKl) (c * lAlign) gam lam = c * totalLoss lRec lKl lAlign gam lam := by
  unfold totalLoss
  rw [<- Int.mul_assoc gam c lKl, Int.mul_comm gam c, Int.mul_assoc c gam lKl]
  rw [<- Int.mul_assoc lam c lAlign, Int.mul_comm lam c, Int.mul_assoc c lam lAlign]
  rw [<- Int.mul_add c lRec (gam * lKl), <- Int.mul_add c (lRec + gam * lKl) (lam * lAlign)]

theorem fmSq_scale (k v z zPrior z0 : Int) :
    fmSq (k * v) (k * z) (k * zPrior) (k * z0) = k * k * fmSq v z zPrior z0 := by
  unfold fmSq
  rw [zRes_scale, <- Int.mul_sub k (zRes z zPrior) z0, <- Int.mul_sub k v (zRes z zPrior - z0)]
  have hf : forall a : Int, (k * a) * (k * a) = k * k * (a * a) := by
    intro a
    rw [Int.mul_assoc k a (k * a), Int.mul_comm a (k * a), Int.mul_assoc k a a, <- Int.mul_assoc k k (a * a)]
  rw [hf (v - (zRes z zPrior - z0))]

end PriorFlowResidualLoss
