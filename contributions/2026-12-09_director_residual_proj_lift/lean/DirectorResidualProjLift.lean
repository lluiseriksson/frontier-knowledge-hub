/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11071
  Mao et al. — Bottleneck Projection-Lifting Residual Update Identities
  (20 theorems, Init-only).
-/

namespace DirectorResidualProjLift

def resLift (h u f p : Int) : Int := h + u * (f - p * h)

def resGap (f p h : Int) : Int := f - p * h

theorem resLift_zero_gap {h u f p : Int} (hg : f = p * h) : resLift h u f p = h := by
  unfold resLift
  rw [hg, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem resLift_zero_u (h f p : Int) : resLift h 0 f p = h := by
  unfold resLift
  rw [Int.zero_mul, Int.add_zero]

theorem resLift_proj {h u f p : Int} (hpu : p * u = 1) : p * resLift h u f p = f := by
  unfold resLift
  rw [Int.mul_add p h (u * (f - p * h)), <- Int.mul_assoc p u (f - p * h), hpu, Int.one_mul]
  rw [Int.add_comm (p * h) (f - p * h), Int.sub_add_cancel]

theorem resLift_delta (h u f p : Int) : resLift h u f p - h = u * resGap f p h := by
  unfold resLift resGap
  rw [Int.add_comm h (u * (f - p * h)), Int.add_sub_cancel]

theorem resLift_idem {h u f p : Int} (hpu : p * u = 1) :
    resLift (resLift h u f p) u f p = resLift h u f p :=
  resLift_zero_gap (resLift_proj hpu).symm

theorem resLift_unit (h f : Int) : resLift h 1 f 1 = f := by
  unfold resLift
  rw [Int.one_mul, Int.one_mul, Int.add_comm h (f - h), Int.sub_add_cancel]

theorem resLift_scale (k h u f p : Int) :
    resLift (k * h) u (k * f) p = k * resLift h u f p := by
  unfold resLift
  rw [<- Int.mul_assoc p k h, Int.mul_comm p k, Int.mul_assoc k p h]
  rw [<- Int.mul_sub k f (p * h), <- Int.mul_assoc u k (f - p * h), Int.mul_comm u k]
  rw [Int.mul_assoc k u (f - p * h), <- Int.mul_add k h (u * (f - p * h))]

theorem resLift_add (h1 h2 u f1 f2 p : Int) :
    resLift (h1 + h2) u (f1 + f2) p = resLift h1 u f1 p + resLift h2 u f2 p := by
  unfold resLift
  rw [Int.mul_add p h1 h2, @Int.sub_eq_add_neg (f1 + f2) (p * h1 + p * h2), @Int.neg_add (p * h1) (p * h2)]
  rw [Int.add_assoc f1 f2 (-(p * h1) + -(p * h2)), Int.add_comm f2 (-(p * h1) + -(p * h2))]
  rw [Int.add_assoc (-(p * h1)) (-(p * h2)) f2, Int.add_comm (-(p * h2)) f2]
  rw [<- Int.add_assoc f1 (-(p * h1)) (f2 + -(p * h2)), Int.mul_add u _ _]
  rw [<- @Int.sub_eq_add_neg f1 (p * h1), <- @Int.sub_eq_add_neg f2 (p * h2)]
  rw [Int.add_assoc h1 h2 (u * (f1 - p * h1) + u * (f2 - p * h2)), Int.add_comm h2 _]
  rw [Int.add_assoc (u * (f1 - p * h1)) (u * (f2 - p * h2)) h2, Int.add_comm (u * (f2 - p * h2)) h2]
  rw [<- Int.add_assoc h1 (u * (f1 - p * h1)) (h2 + u * (f2 - p * h2))]

theorem resLift_neg (h u f p : Int) : resLift (-h) u (-f) p = -(resLift h u f p) := by
  unfold resLift
  rw [Int.mul_neg p h, @Int.sub_eq_add_neg (-f) (-(p * h)), @Int.sub_eq_add_neg f (p * h)]
  rw [<- @Int.neg_add f (-(p * h)), Int.mul_neg u _, <- @Int.neg_add h (u * (f + -(p * h)))]

theorem resLift_mono_f {h u f1 f2 p : Int} (hu : 0 <= u) (hf : f1 <= f2) :
    resLift h u f1 p <= resLift h u f2 p := by
  unfold resLift
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left (Int.sub_le_sub_right hf (p * h)) hu) h

theorem resLift_anti_h {h u f1 f2 p : Int} (hu : u <= 0) (hf : f2 <= f1) :
    resLift h u f1 p <= resLift h u f2 p := by
  unfold resLift
  have h1 : f2 - p * h <= f1 - p * h := Int.sub_le_sub_right hf (p * h)
  have hnu : 0 <= -u := Int.neg_nonneg_of_nonpos hu
  have hm := Int.mul_le_mul_of_nonneg_left h1 hnu
  rw [Int.neg_mul, Int.neg_mul] at hm
  have hm2 := Int.neg_le_neg hm
  rw [Int.neg_neg, Int.neg_neg] at hm2
  exact Int.add_le_add_left hm2 h

theorem resLift_ge_h {h u f p : Int} (hu : 0 <= u) (hg : p * h <= f) :
    h <= resLift h u f p := by
  unfold resLift
  have t := Int.add_le_add_left (Int.mul_nonneg hu (Int.sub_nonneg_of_le hg)) h
  rw [Int.add_zero] at t
  exact t

theorem resLift_le_h {h u f p : Int} (hu : 0 <= u) (hg : f <= p * h) :
    resLift h u f p <= h := by
  unfold resLift
  have hn : 0 <= -(f - p * h) := by
    rw [@Int.neg_sub f (p * h)]
    exact Int.sub_nonneg_of_le hg
  have hm : 0 <= -(u * (f - p * h)) := by
    rw [<- Int.mul_neg u (f - p * h)]
    exact Int.mul_nonneg hu hn
  have hm2 := Int.neg_le_neg hm
  rw [Int.neg_zero, Int.neg_neg] at hm2
  have t := Int.add_le_add_left hm2 h
  rw [Int.add_zero] at t
  exact t

theorem resGap_eq_zero (p h : Int) : resGap (p * h) p h = 0 := by
  unfold resGap
  exact Int.sub_self (p * h)

theorem resGap_add (f1 f2 p h1 h2 : Int) :
    resGap (f1 + f2) p (h1 + h2) = resGap f1 p h1 + resGap f2 p h2 := by
  unfold resGap
  rw [Int.mul_add p h1 h2, @Int.sub_eq_add_neg (f1 + f2) (p * h1 + p * h2), @Int.neg_add (p * h1) (p * h2)]
  rw [Int.add_assoc f1 f2 (-(p * h1) + -(p * h2)), Int.add_comm f2 (-(p * h1) + -(p * h2))]
  rw [Int.add_assoc (-(p * h1)) (-(p * h2)) f2, Int.add_comm (-(p * h2)) f2]
  rw [<- Int.add_assoc f1 (-(p * h1)) (f2 + -(p * h2))]
  rw [<- @Int.sub_eq_add_neg f1 (p * h1), <- @Int.sub_eq_add_neg f2 (p * h2)]

theorem resGap_scale (k f p h : Int) : resGap (k * f) p (k * h) = k * resGap f p h := by
  unfold resGap
  rw [<- Int.mul_assoc p k h, Int.mul_comm p k, Int.mul_assoc k p h, <- Int.mul_sub k f (p * h)]

theorem resLift_diff_f (h u f1 f2 p : Int) :
    resLift h u f2 p - resLift h u f1 p = u * (f2 - f1) := by
  unfold resLift
  rw [@Int.sub_eq_add_neg (h + u * (f2 - p * h)) (h + u * (f1 - p * h)), @Int.neg_add h _]
  rw [Int.add_comm h (u * (f2 - p * h)), Int.add_assoc (u * (f2 - p * h)) h _]
  rw [<- Int.add_assoc h (-h) _, Int.add_right_neg, Int.zero_add]
  rw [<- @Int.sub_eq_add_neg (u * (f2 - p * h)) (u * (f1 - p * h)), <- Int.mul_sub u (f2 - p * h) (f1 - p * h)]
  have hd : (f2 - p * h) - (f1 - p * h) = f2 - f1 := by
    rw [@Int.sub_eq_add_neg f2 (p * h), @Int.sub_eq_add_neg f1 (p * h)]
    rw [@Int.sub_eq_add_neg (f2 + -(p * h)) (f1 + -(p * h)), @Int.neg_add f1 (-(p * h)), Int.neg_neg]
    rw [Int.add_assoc f2 (-(p * h)) (-f1 + p * h), Int.add_comm (-f1) (p * h)]
    rw [<- Int.add_assoc (-(p * h)) (p * h) (-f1), Int.add_left_neg, Int.zero_add]
    rw [<- @Int.sub_eq_add_neg f2 f1]
  rw [hd]

theorem resLift_comp_f (h u f1 f2 p : Int) (hpu : p * u = 1) :
    resLift (resLift h u f1 p) u f2 p = resLift h u f2 p := by
  have hp := resLift_proj hpu (h := h) (u := u) (f := f1) (p := p)
  unfold resLift at hp
  unfold resLift
  rw [hp]
  rw [Int.add_assoc h (u * (f1 - p * h)) (u * (f2 - f1))]
  rw [<- Int.mul_add u (f1 - p * h) (f2 - f1)]
  have hs : (f1 - p * h) + (f2 - f1) = f2 - p * h := by
    rw [@Int.sub_eq_add_neg f1 (p * h), @Int.sub_eq_add_neg f2 f1, Int.add_comm f1 (-(p * h))]
    rw [Int.add_assoc (-(p * h)) f1 (f2 + -f1), Int.add_comm f2 (-f1), <- Int.add_assoc f1 (-f1) f2]
    rw [Int.add_right_neg, Int.zero_add, Int.add_comm (-(p * h)) f2, <- @Int.sub_eq_add_neg f2 (p * h)]
  rw [hs]

theorem resLift_zero_p (h u f : Int) : resLift h u f 0 = h + u * f := by
  unfold resLift
  rw [Int.zero_mul, Int.sub_zero]

theorem resLift_unit_h_zero (u f p : Int) : resLift 0 u f p = u * f := by
  unfold resLift
  rw [Int.mul_zero, Int.sub_zero, Int.zero_add]

end DirectorResidualProjLift
