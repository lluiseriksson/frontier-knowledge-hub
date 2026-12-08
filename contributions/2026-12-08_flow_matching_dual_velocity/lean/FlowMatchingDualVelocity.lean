/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11238
  Vo & Quan — SignFML Latent Flow Matching Linear OT Path & Dual Velocity
  (20 theorems, Init-only).
-/

namespace FlowMatchingDualVelocity

def otPath (scale t z0 z1 : Int) : Int := (scale - t) * z0 + t * z1

def otPathDrift (scale t z0 z1 : Int) : Int := scale * z0 + t * (z1 - z0)

def dualVel (vf lam vp : Int) : Int := vf + lam * vp

def priorErrSq (vp u : Int) : Int := (vp - u) * (vp - u)

theorem fm_sq_nonneg (x : Int) : 0 <= x * x := by
  match Int.le_total 0 x with
  | Or.inl h => exact Int.mul_nonneg h h
  | Or.inr h =>
    rw [<- Int.neg_mul_neg x x]
    exact Int.mul_nonneg (Int.neg_nonneg_of_nonpos h) (Int.neg_nonneg_of_nonpos h)

theorem otPath_eq_drift (scale t z0 z1 : Int) :
    otPath scale t z0 z1 = otPathDrift scale t z0 z1 := by
  unfold otPath otPathDrift
  rw [Int.sub_mul scale t z0, Int.mul_sub t z1 z0]
  rw [@Int.sub_eq_add_neg (scale * z0) (t * z0), @Int.sub_eq_add_neg (t * z1) (t * z0)]
  rw [Int.add_assoc (scale * z0) (-(t * z0)) (t * z1)]
  rw [Int.add_comm (-(t * z0)) (t * z1)]

theorem otPath_at_zero (scale z0 z1 : Int) : otPath scale 0 z0 z1 = scale * z0 := by
  unfold otPath
  rw [Int.sub_zero, Int.zero_mul, Int.add_zero]

theorem otPath_at_end (scale z0 z1 : Int) : otPath scale scale z0 z1 = scale * z1 := by
  unfold otPath
  rw [Int.sub_self, Int.zero_mul, Int.zero_add]

theorem otPath_symm (scale t z0 z1 : Int) :
    otPath scale t z0 z1 = otPath scale (scale - t) z1 z0 := by
  unfold otPath
  rw [@Int.sub_eq_add_neg scale (scale - t), @Int.neg_sub scale t]
  rw [Int.add_comm scale (t - scale), @Int.sub_eq_add_neg t scale]
  rw [Int.add_assoc t (-scale) scale, Int.add_left_neg, Int.add_zero]
  rw [Int.add_comm]

theorem otPath_const (scale t z : Int) : otPath scale t z z = scale * z := by
  rw [otPath_eq_drift]
  unfold otPathDrift
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem otPath_ge_start {scale t z0 z1 : Int} (ht : 0 <= t) (hz : z0 <= z1) :
    scale * z0 <= otPath scale t z0 z1 := by
  rw [otPath_eq_drift]
  unfold otPathDrift
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg ht (Int.sub_nonneg_of_le hz))

theorem otPath_le_end {scale t z0 z1 : Int} (ht : t <= scale) (hz : z0 <= z1) :
    otPath scale t z0 z1 <= scale * z1 := by
  unfold otPath
  have hm : (scale - t) * z0 <= (scale - t) * z1 :=
    Int.mul_le_mul_of_nonneg_left hz (Int.sub_nonneg_of_le ht)
  have ha := Int.add_le_add_right hm (t * z1)
  rw [<- Int.add_mul (scale - t) t z1, Int.sub_add_cancel] at ha
  exact ha

theorem otPath_shift (scale t z0 z1 c : Int) :
    otPath scale t (z0 + c) (z1 + c) = otPath scale t z0 z1 + scale * c := by
  rw [otPath_eq_drift, otPath_eq_drift]
  unfold otPathDrift
  rw [Int.add_sub_add_right z1 c z0, Int.mul_add scale z0 c]
  rw [Int.add_assoc (scale * z0) (scale * c) (t * (z1 - z0)), Int.add_comm (scale * c) (t * (z1 - z0))]
  rw [<- Int.add_assoc (scale * z0) (t * (z1 - z0)) (scale * c)]

theorem dualVel_no_prior (vf vp : Int) : dualVel vf 0 vp = vf := by
  unfold dualVel
  rw [Int.zero_mul, Int.add_zero]

theorem dualVel_unit_prior (vf vp : Int) : dualVel vf 1 vp = vf + vp := by
  unfold dualVel
  rw [Int.one_mul]

theorem dualVel_mono_vf {v1 v2 lam vp : Int} (h : v1 <= v2) :
    dualVel v1 lam vp <= dualVel v2 lam vp :=
  Int.add_le_add_right h (lam * vp)

theorem dualVel_mono_vp {vf lam p1 p2 : Int} (hl : 0 <= lam) (hp : p1 <= p2) :
    dualVel vf lam p1 <= dualVel vf lam p2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hp hl) vf

theorem dualVel_ge_flow {vf lam vp : Int} (hl : 0 <= lam) (hp : 0 <= vp) :
    vf <= dualVel vf lam vp :=
  Int.le_add_of_nonneg_right (Int.mul_nonneg hl hp)

theorem priorErrSq_nonneg (vp u : Int) : 0 <= priorErrSq vp u :=
  fm_sq_nonneg (vp - u)

theorem priorErrSq_exact (u : Int) : priorErrSq u u = 0 := by
  unfold priorErrSq
  rw [Int.sub_self, Int.mul_zero]

theorem priorErrSq_symm (vp u : Int) : priorErrSq vp u = priorErrSq u vp := by
  unfold priorErrSq
  rw [<- Int.neg_sub u vp, Int.neg_mul_neg]

theorem otPath_sample : otPath 4 1 (-2) 6 = 0 := rfl

theorem dualVel_sample : dualVel 7 1 8 = 15 := rfl

theorem priorErrSq_sample : priorErrSq 5 8 = 9 := rfl

end FlowMatchingDualVelocity
