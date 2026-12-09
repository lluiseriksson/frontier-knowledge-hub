/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11119
  Minquan Gao — VAE Reparameterized Gaussian Deviation & Pixel Reconstruction MSE
  (20 theorems, Init-only).
-/

namespace LipsyncGaussianReparam

def vaeSample (mu sig eps : Int) : Int := mu + sig * eps

def vaeDevSq (mu sig eps : Int) : Int :=
  (vaeSample mu sig eps - mu) * (vaeSample mu sig eps - mu)

def pixelMse2 (p1 p2 t1 t2 : Int) : Int :=
  (p1 - t1) * (p1 - t1) + (p2 - t2) * (p2 - t2)

theorem lp_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem vaeSample_dev (mu sig eps : Int) : vaeSample mu sig eps - mu = sig * eps := by
  unfold vaeSample
  rw [Int.add_comm mu (sig * eps), Int.add_sub_cancel]

theorem vaeDevSq_factored (mu sig eps : Int) : vaeDevSq mu sig eps = sig * sig * (eps * eps) := by
  unfold vaeDevSq
  rw [vaeSample_dev]
  rw [Int.mul_assoc sig eps (sig * eps), Int.mul_comm eps (sig * eps)]
  rw [Int.mul_assoc sig eps eps, <- Int.mul_assoc sig sig (eps * eps)]

theorem vaeDevSq_nonneg (mu sig eps : Int) : 0 <= vaeDevSq mu sig eps := by
  rw [vaeDevSq_factored]
  exact Int.mul_nonneg (lp_sq_nonneg sig) (lp_sq_nonneg eps)

theorem vaeDevSq_invar_mu (m1 m2 sig eps : Int) : vaeDevSq m1 sig eps = vaeDevSq m2 sig eps := by
  rw [vaeDevSq_factored, vaeDevSq_factored]

theorem vaeDevSq_determ (mu eps : Int) : vaeDevSq mu 0 eps = 0 := by
  rw [vaeDevSq_factored, Int.mul_zero 0, Int.zero_mul]

theorem vaeDevSq_zero_eps (mu sig : Int) : vaeDevSq mu sig 0 = 0 := by
  rw [vaeDevSq_factored, Int.mul_zero 0, Int.mul_zero]

theorem vaeDevSq_even_eps (mu sig eps : Int) : vaeDevSq mu sig (-eps) = vaeDevSq mu sig eps := by
  rw [vaeDevSq_factored, vaeDevSq_factored, Int.neg_mul_neg]

theorem vaeDevSq_even_sig (mu sig eps : Int) : vaeDevSq mu (-sig) eps = vaeDevSq mu sig eps := by
  rw [vaeDevSq_factored, vaeDevSq_factored, Int.neg_mul_neg]

theorem vaeDevSq_scale_sig (mu k sig eps : Int) :
    vaeDevSq mu (k * sig) eps = k * k * vaeDevSq mu sig eps := by
  rw [vaeDevSq_factored, vaeDevSq_factored]
  have hk : k * sig * (k * sig) = k * k * (sig * sig) := by
    rw [Int.mul_assoc k sig (k * sig), Int.mul_comm sig (k * sig), Int.mul_assoc k sig sig, <- Int.mul_assoc k k (sig * sig)]
  rw [hk, Int.mul_assoc (k * k) (sig * sig) (eps * eps)]

theorem pixelMse2_nonneg (p1 p2 t1 t2 : Int) : 0 <= pixelMse2 p1 p2 t1 t2 :=
  Int.add_nonneg (lp_sq_nonneg (p1 - t1)) (lp_sq_nonneg (p2 - t2))

theorem pixelMse2_exact (t1 t2 : Int) : pixelMse2 t1 t2 t1 t2 = 0 := by
  unfold pixelMse2
  rw [Int.sub_self t1, Int.sub_self t2, Int.mul_zero 0, Int.add_zero]

theorem pixelMse2_symm (p1 p2 t1 t2 : Int) : pixelMse2 p1 p2 t1 t2 = pixelMse2 t1 t2 p1 p2 := by
  unfold pixelMse2
  rw [<- Int.neg_sub t1 p1, Int.neg_mul_neg, <- Int.neg_sub t2 p2, Int.neg_mul_neg]

theorem pixelMse2_shift (p1 p2 t1 t2 c1 c2 : Int) :
    pixelMse2 (p1 + c1) (p2 + c2) (t1 + c1) (t2 + c2) = pixelMse2 p1 p2 t1 t2 := by
  unfold pixelMse2
  rw [Int.add_sub_add_right p1 c1 t1, Int.add_sub_add_right p2 c2 t2]

theorem pixelMse2_scale (k p1 p2 t1 t2 : Int) :
    pixelMse2 (k * p1) (k * p2) (k * t1) (k * t2) = k * k * pixelMse2 p1 p2 t1 t2 := by
  unfold pixelMse2
  rw [<- Int.mul_sub k p1 t1, <- Int.mul_sub k p2 t2]
  have h1 : k * (p1 - t1) * (k * (p1 - t1)) = k * k * ((p1 - t1) * (p1 - t1)) := by
    rw [Int.mul_assoc k (p1 - t1) (k * (p1 - t1)), Int.mul_comm (p1 - t1) (k * (p1 - t1))]
    rw [Int.mul_assoc k (p1 - t1) (p1 - t1), <- Int.mul_assoc k k ((p1 - t1) * (p1 - t1))]
  have h2 : k * (p2 - t2) * (k * (p2 - t2)) = k * k * ((p2 - t2) * (p2 - t2)) := by
    rw [Int.mul_assoc k (p2 - t2) (k * (p2 - t2)), Int.mul_comm (p2 - t2) (k * (p2 - t2))]
    rw [Int.mul_assoc k (p2 - t2) (p2 - t2), <- Int.mul_assoc k k ((p2 - t2) * (p2 - t2))]
  rw [h1, h2, <- Int.mul_add (k * k)]

theorem pixelMse2_ge_1 (p1 p2 t1 t2 : Int) : (p1 - t1) * (p1 - t1) <= pixelMse2 p1 p2 t1 t2 := by
  unfold pixelMse2
  have h1 := Int.add_le_add_left (lp_sq_nonneg (p2 - t2)) ((p1 - t1) * (p1 - t1))
  rw [Int.add_zero] at h1
  exact h1

theorem vaeSample_sample : vaeSample 3 4 2 = 11 := rfl

theorem vaeDevSq_sample : vaeDevSq 3 4 2 = 64 := rfl

theorem pixelMse2_sample : pixelMse2 10 20 14 16 = 32 := rfl

theorem pixelMse2_zero_sample : pixelMse2 50 50 50 50 = 0 := rfl

end LipsyncGaussianReparam
