/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11297
  Akniou et al. — Column-Generation Barycenter Metric & Parallel-Axis Theorem
  (20 theorems, Init-only).
-/

namespace ColumnGenBarycenterMetric

def dist2Sq (ub vb ur vr : Int) : Int :=
  (ub - ur) * (ub - ur) + (vb - vr) * (vb - vr)

def paraAxis1 (u1 u2 ur : Int) : Int :=
  (u1 - ur) * (u1 - ur) + (u2 - ur) * (u2 - ur)

theorem cg_sq_nonneg (u : Int) : 0 <= u * u := by
  cases (inferInstance : Decidable (0 <= u)) with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse hn =>
    have hneg := Int.neg_nonneg_of_nonpos (Int.le_of_lt (Int.lt_of_not_ge hn))
    have hm := Int.mul_nonneg hneg hneg
    rw [Int.neg_mul_neg] at hm
    exact hm

theorem dist2Sq_nonneg (ub vb ur vr : Int) : 0 <= dist2Sq ub vb ur vr :=
  Int.add_nonneg (cg_sq_nonneg _) (cg_sq_nonneg _)

theorem dist2Sq_zero (u v : Int) : dist2Sq u v u v = 0 := by
  unfold dist2Sq
  rw [Int.sub_self, Int.sub_self, Int.mul_zero, Int.add_zero]

theorem dist2Sq_symm (u1 v1 u2 v2 : Int) : dist2Sq u1 v1 u2 v2 = dist2Sq u2 v2 u1 v1 := by
  unfold dist2Sq
  have hu : (u1 - u2) * (u1 - u2) = (u2 - u1) * (u2 - u1) := by
    rw [<- Int.neg_sub u2 u1, Int.neg_mul_neg]
  have hv : (v1 - v2) * (v1 - v2) = (v2 - v1) * (v2 - v1) := by
    rw [<- Int.neg_sub v2 v1, Int.neg_mul_neg]
  rw [hu, hv]

theorem dist2Sq_shift (ub vb ur vr du dv : Int) :
    dist2Sq (ub + du) (vb + dv) (ur + du) (vr + dv) = dist2Sq ub vb ur vr := by
  unfold dist2Sq
  rw [Int.add_sub_add_right ub du ur, Int.add_sub_add_right vb dv vr]

theorem dist2Sq_ge_u (ub vb ur vr : Int) : (ub - ur) * (ub - ur) <= dist2Sq ub vb ur vr := by
  unfold dist2Sq
  have h := Int.add_le_add_left (cg_sq_nonneg (vb - vr)) ((ub - ur) * (ub - ur))
  rw [Int.add_zero] at h
  exact h

theorem dist2Sq_ge_v (ub vb ur vr : Int) : (vb - vr) * (vb - vr) <= dist2Sq ub vb ur vr := by
  unfold dist2Sq
  have h := Int.add_le_add_right (cg_sq_nonneg (ub - ur)) ((vb - vr) * (vb - vr))
  rw [Int.zero_add] at h
  exact h

theorem dist2Sq_swap_axes (ub vb ur vr : Int) :
    dist2Sq ub vb ur vr = dist2Sq vb ub vr ur := by
  unfold dist2Sq
  exact Int.add_comm ((ub - ur) * (ub - ur)) ((vb - vr) * (vb - vr))

theorem paraAxis1_nonneg (u1 u2 ur : Int) : 0 <= paraAxis1 u1 u2 ur :=
  Int.add_nonneg (cg_sq_nonneg _) (cg_sq_nonneg _)

theorem paraAxis1_symm (u1 u2 ur : Int) : paraAxis1 u1 u2 ur = paraAxis1 u2 u1 ur :=
  Int.add_comm ((u1 - ur) * (u1 - ur)) ((u2 - ur) * (u2 - ur))

theorem paraAxis1_shift (u1 u2 ur s : Int) :
    paraAxis1 (u1 + s) (u2 + s) (ur + s) = paraAxis1 u1 u2 ur := by
  unfold paraAxis1
  rw [Int.add_sub_add_right u1 s ur, Int.add_sub_add_right u2 s ur]

theorem paraAxis1_equal_ref (u ur : Int) : paraAxis1 u u ur = 2 * ((u - ur) * (u - ur)) := by
  unfold paraAxis1
  exact (Int.two_mul ((u - ur) * (u - ur))).symm

theorem paraAxis1_zero_ref (u : Int) : paraAxis1 u u u = 0 := by
  unfold paraAxis1
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem dist2Sq_mono_u {u1 u2 vb ur vr : Int} (hu : ur <= u1) (hle : u1 <= u2) :
    dist2Sq u1 vb ur vr <= dist2Sq u2 vb ur vr := by
  unfold dist2Sq
  have h0 : 0 <= u1 - ur := Int.sub_nonneg_of_le hu
  have hsub : u1 - ur <= u2 - ur := Int.sub_le_sub_right hle ur
  exact Int.add_le_add_right (Int.mul_le_mul hsub hsub h0 (Int.le_trans h0 hsub)) ((vb - vr) * (vb - vr))

theorem dist2Sq_mono_v {ub v1 v2 ur vr : Int} (hv : vr <= v1) (hle : v1 <= v2) :
    dist2Sq ub v1 ur vr <= dist2Sq ub v2 ur vr := by
  unfold dist2Sq
  have h0 : 0 <= v1 - vr := Int.sub_nonneg_of_le hv
  have hsub : v1 - vr <= v2 - vr := Int.sub_le_sub_right hle vr
  exact Int.add_le_add_left (Int.mul_le_mul hsub hsub h0 (Int.le_trans h0 hsub)) ((ub - ur) * (ub - ur))

theorem dist2Sq_zero_origin : dist2Sq 0 0 0 0 = 0 := rfl

theorem dist2Sq_sample34 : dist2Sq 4 6 1 2 = 25 := rfl

theorem dist2Sq_sample_same : dist2Sq 5 7 5 7 = 0 := rfl

theorem paraAxis1_sample : paraAxis1 2 6 3 = 10 := rfl

theorem paraAxis1_barycenter_sample : paraAxis1 2 6 4 = 8 := rfl

end ColumnGenBarycenterMetric
