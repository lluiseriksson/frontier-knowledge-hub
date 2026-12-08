/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11166
  Halaburda, He & Li — PBFT Consensus Multiprior Commit Utility & Threshold Theorems
  (20 theorems, Init-only).
-/

namespace PbftByzantineMinPayoff

def commitPayoff (scale pr r c : Int) : Int := pr * r - (scale - pr) * c

def commitPayoffLinear (scale pr r c : Int) : Int := pr * (r + c) - scale * c

theorem commitPayoff_eq_linear (scale pr r c : Int) :
    commitPayoff scale pr r c = commitPayoffLinear scale pr r c := by
  unfold commitPayoff commitPayoffLinear
  rw [Int.sub_mul scale pr c, Int.mul_add pr r c]
  rw [@Int.sub_eq_add_neg (pr * r) (scale * c - pr * c), @Int.neg_sub (scale * c) (pr * c)]
  rw [@Int.sub_eq_add_neg (pr * c) (scale * c), Int.add_comm (pr * c) (-(scale * c))]
  rw [<- Int.add_assoc (pr * r) (-(scale * c)) (pr * c), Int.add_comm (pr * r + -(scale * c)) (pr * c)]
  rw [<- Int.add_assoc (pr * c) (pr * r) (-(scale * c)), Int.add_comm (pr * c) (pr * r)]
  rw [<- @Int.sub_eq_add_neg (pr * r + pr * c) (scale * c)]

theorem commitPayoff_p0 (scale r c : Int) : commitPayoff scale 0 r c = -(scale * c) := by
  rw [commitPayoff_eq_linear]
  unfold commitPayoffLinear
  rw [Int.zero_mul (r + c), Int.zero_sub]

theorem commitPayoff_pscale (scale r c : Int) : commitPayoff scale scale r c = scale * r := by
  unfold commitPayoff
  rw [Int.sub_self, Int.zero_mul c, Int.sub_zero]

theorem commitPayoff_ge_floor {scale pr r c : Int} (hpr : 0 <= pr) (hrc : 0 <= r + c) :
    -(scale * c) <= commitPayoff scale pr r c := by
  rw [commitPayoff_eq_linear]
  unfold commitPayoffLinear
  rw [@Int.sub_eq_add_neg (pr * (r + c)) (scale * c)]
  have h1 := Int.add_le_add_right (Int.mul_nonneg hpr hrc) (-(scale * c))
  rw [Int.zero_add] at h1
  exact h1

theorem commitPayoff_le_ceil {scale pr r c : Int} (hps : pr <= scale) (hrc : 0 <= r + c) :
    commitPayoff scale pr r c <= scale * r := by
  rw [commitPayoff_eq_linear]
  unfold commitPayoffLinear
  have hr : scale * r = scale * (r + c) - scale * c := by
    rw [Int.mul_add scale r c, Int.add_sub_cancel]
  rw [hr]
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_right hps hrc) (scale * c)

theorem commitPayoff_mono_p {scale p1 p2 r c : Int} (hrc : 0 <= r + c) (hp : p1 <= p2) :
    commitPayoff scale p1 r c <= commitPayoff scale p2 r c := by
  rw [commitPayoff_eq_linear, commitPayoff_eq_linear]
  unfold commitPayoffLinear
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_right hp hrc) (scale * c)

theorem commitPayoff_mono_r {scale pr r1 r2 c : Int} (hpr : 0 <= pr) (hr : r1 <= r2) :
    commitPayoff scale pr r1 c <= commitPayoff scale pr r2 c := by
  unfold commitPayoff
  exact Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hr hpr) ((scale - pr) * c)

theorem commitPayoff_anti_c {scale pr r c1 c2 : Int} (hps : pr <= scale) (hc : c1 <= c2) :
    commitPayoff scale pr r c2 <= commitPayoff scale pr r c1 := by
  unfold commitPayoff
  exact Int.sub_le_sub_left (Int.mul_le_mul_of_nonneg_left hc (Int.sub_nonneg_of_le hps)) (pr * r)

theorem commitPayoff_scale_rc (k scale pr r c : Int) :
    commitPayoff scale pr (k * r) (k * c) = k * commitPayoff scale pr r c := by
  unfold commitPayoff
  rw [<- Int.mul_assoc pr k r, Int.mul_comm pr k, Int.mul_assoc k pr r]
  rw [<- Int.mul_assoc (scale - pr) k c, Int.mul_comm (scale - pr) k, Int.mul_assoc k (scale - pr) c]
  rw [<- Int.mul_sub k (pr * r) ((scale - pr) * c)]

theorem commitPayoff_scale_prob (k scale pr r c : Int) :
    commitPayoff (k * scale) (k * pr) r c = k * commitPayoff scale pr r c := by
  unfold commitPayoff
  rw [<- Int.mul_sub k scale pr, Int.mul_assoc k pr r, Int.mul_assoc k (scale - pr) c]
  rw [<- Int.mul_sub k (pr * r) ((scale - pr) * c)]

theorem commitPayoff_zero_reward {scale pr c : Int} (hps : pr <= scale) (hc : 0 <= c) :
    commitPayoff scale pr 0 c <= 0 := by
  unfold commitPayoff
  rw [Int.mul_zero pr, Int.zero_sub]
  exact Int.neg_nonpos_of_nonneg (Int.mul_nonneg (Int.sub_nonneg_of_le hps) hc)

theorem commitPayoff_zero_cost {scale pr r : Int} (hpr : 0 <= pr) (hr : 0 <= r) :
    0 <= commitPayoff scale pr r 0 := by
  unfold commitPayoff
  rw [Int.mul_zero (scale - pr), Int.sub_zero]
  exact Int.mul_nonneg hpr hr

theorem commitPayoff_equal_rc (scale pr v : Int) :
    commitPayoff scale pr v v = (2 * pr - scale) * v := by
  rw [commitPayoff_eq_linear]
  unfold commitPayoffLinear
  rw [<- Int.two_mul v, <- Int.mul_assoc pr 2 v, Int.mul_comm pr 2]
  rw [<- Int.sub_mul (2 * pr) scale v]

theorem commitPayoff_symm_gap (r c : Int) :
    commitPayoff 2 1 r c = r - c := by
  unfold commitPayoff
  have h21 : (2 : Int) - 1 = 1 := rfl
  rw [h21, Int.one_mul, Int.one_mul]

theorem commitPayoff_threshold_eq {scale pr r c : Int} (h : pr * (r + c) = scale * c) :
    commitPayoff scale pr r c = 0 := by
  rw [commitPayoff_eq_linear]
  unfold commitPayoffLinear
  rw [h, Int.sub_self]

theorem commitPayoff_nonneg_iff_num {scale pr r c : Int} (h : scale * c <= pr * (r + c)) :
    0 <= commitPayoff scale pr r c := by
  rw [commitPayoff_eq_linear]
  unfold commitPayoffLinear
  exact Int.sub_nonneg_of_le h

theorem commitPayoff_neg_iff_num {scale pr r c : Int} (h : pr * (r + c) <= scale * c) :
    commitPayoff scale pr r c <= 0 := by
  rw [commitPayoff_eq_linear]
  unfold commitPayoffLinear
  exact Int.sub_nonpos_of_le h

theorem commitPayoff_sample : commitPayoff 12 9 10 2 = 84 := rfl

theorem commitPayoff_thresh_sample : commitPayoff 12 2 10 2 = 0 := rfl

theorem commitPayoff_below_sample : commitPayoff 8 1 10 2 = -4 := by decide

end PbftByzantineMinPayoff
