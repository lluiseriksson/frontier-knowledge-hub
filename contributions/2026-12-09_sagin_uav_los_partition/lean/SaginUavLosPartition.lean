/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10973
  Ma et al. — Space-Air-Ground MEC UAV LoS/NLoS Partition & Convex Gain Envelope
  (20 theorems, Init-only).
-/

namespace SaginUavLosPartition

def losDen (a b : Int) : Int := a + b

def mixGain (a b rl rn : Int) : Int := a * rl + b * rn

theorem losDen_ge_left {a b : Int} (hb : 0 <= b) : a <= losDen a b := by
  unfold losDen
  have h := Int.add_le_add_left hb a
  rw [Int.add_zero] at h
  exact h

theorem losDen_ge_right {a b : Int} (ha : 0 <= a) : b <= losDen a b := by
  unfold losDen
  have h := Int.add_le_add_right ha b
  rw [Int.zero_add] at h
  exact h

theorem losDen_pos_left {a b : Int} (ha : 0 < a) (hb : 0 <= b) : 0 < losDen a b :=
  Int.add_pos_of_pos_of_nonneg ha hb

theorem losDen_nonneg {a b : Int} (ha : 0 <= a) (hb : 0 <= b) : 0 <= losDen a b :=
  Int.add_nonneg ha hb

theorem losDen_sub_left (a b : Int) : losDen a b - a = b := by
  unfold losDen
  rw [Int.add_comm a b, Int.add_sub_cancel]

theorem losDen_sub_right (a b : Int) : losDen a b - b = a := by
  unfold losDen
  exact Int.add_sub_cancel a b

theorem mixGain_excess (a b rl rn : Int) :
    mixGain a b rl rn = losDen a b * rn + a * (rl - rn) := by
  unfold mixGain losDen
  rw [Int.add_mul a b rn, Int.mul_sub a rl rn]
  rw [@Int.sub_eq_add_neg (a * rl) (a * rn), Int.add_assoc (a * rn) (b * rn) (a * rl + -(a * rn))]
  rw [Int.add_comm (b * rn) (a * rl + -(a * rn)), <- Int.add_assoc (a * rn) (a * rl + -(a * rn)) (b * rn)]
  rw [Int.add_comm (a * rl) (-(a * rn)), <- Int.add_assoc (a * rn) (-(a * rn)) (a * rl)]
  rw [Int.add_right_neg, Int.zero_add]

theorem mixGain_deficit (a b rl rn : Int) :
    losDen a b * rl - mixGain a b rl rn = b * (rl - rn) := by
  unfold mixGain losDen
  rw [Int.add_mul a b rl, Int.mul_sub b rl rn]
  rw [@Int.sub_eq_add_neg (a * rl + b * rl) (a * rl + b * rn), @Int.neg_add (a * rl) (b * rn)]
  rw [Int.add_assoc (a * rl) (b * rl) (-(a * rl) + -(b * rn)), Int.add_comm (b * rl) (-(a * rl) + -(b * rn))]
  rw [Int.add_assoc (-(a * rl)) (-(b * rn)) (b * rl)]
  rw [<- Int.add_assoc (a * rl) (-(a * rl)) (-(b * rn) + b * rl), Int.add_right_neg, Int.zero_add]
  rw [Int.add_comm (-(b * rn)) (b * rl), <- @Int.sub_eq_add_neg (b * rl) (b * rn)]

theorem mixGain_ge_rn {a b rl rn : Int} (ha : 0 <= a) (hr : rn <= rl) :
    losDen a b * rn <= mixGain a b rl rn := by
  rw [mixGain_excess]
  have h := Int.add_le_add_left (Int.mul_nonneg ha (Int.sub_nonneg_of_le hr)) (losDen a b * rn)
  rw [Int.add_zero] at h
  exact h

theorem mixGain_le_rl {a b rl rn : Int} (hb : 0 <= b) (hr : rn <= rl) :
    mixGain a b rl rn <= losDen a b * rl := by
  apply Int.le_of_sub_nonneg
  rw [mixGain_deficit]
  exact Int.mul_nonneg hb (Int.sub_nonneg_of_le hr)

theorem mixGain_between {a b rl rn : Int} (ha : 0 <= a) (hb : 0 <= b) (hr : rn <= rl) :
    losDen a b * rn <= mixGain a b rl rn /\ mixGain a b rl rn <= losDen a b * rl :=
  And.intro (mixGain_ge_rn ha hr) (mixGain_le_rl hb hr)

theorem mixGain_pure_los (a rl rn : Int) : mixGain a 0 rl rn = a * rl := by
  unfold mixGain
  rw [Int.zero_mul, Int.add_zero]

theorem mixGain_pure_nlos (b rl rn : Int) : mixGain 0 b rl rn = b * rn := by
  unfold mixGain
  rw [Int.zero_mul, Int.zero_add]

theorem mixGain_eq_gains (a b g : Int) : mixGain a b g g = losDen a b * g := by
  unfold mixGain losDen
  exact (Int.add_mul a b g).symm

theorem mixGain_nonneg {a b rl rn : Int} (ha : 0 <= a) (hb : 0 <= b) (hl : 0 <= rl) (hn : 0 <= rn) :
    0 <= mixGain a b rl rn := by
  unfold mixGain
  exact Int.add_nonneg (Int.mul_nonneg ha hl) (Int.mul_nonneg hb hn)

theorem mixGain_mono_gains {a b r1 r2 n1 n2 : Int}
    (ha : 0 <= a) (hb : 0 <= b) (hl : r1 <= r2) (hn : n1 <= n2) :
    mixGain a b r1 n1 <= mixGain a b r2 n2 := by
  unfold mixGain
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left hl ha) (Int.mul_le_mul_of_nonneg_left hn hb)

theorem mixGain_scale_weights (k a b rl rn : Int) :
    mixGain (k * a) (k * b) rl rn = k * mixGain a b rl rn := by
  unfold mixGain
  rw [Int.mul_assoc k a rl, Int.mul_assoc k b rn, <- Int.mul_add k (a * rl) (b * rn)]

theorem mixGain_scale_gains (k a b rl rn : Int) :
    mixGain a b (k * rl) (k * rn) = k * mixGain a b rl rn := by
  unfold mixGain
  rw [<- Int.mul_assoc a k rl, Int.mul_comm a k, Int.mul_assoc k a rl]
  rw [<- Int.mul_assoc b k rn, Int.mul_comm b k, Int.mul_assoc k b rn]
  rw [<- Int.mul_add k (a * rl) (b * rn)]

theorem mixGain_shift_weight {a1 a2 b rl rn : Int} (ha : a1 <= a2) (hr : 0 <= rl) :
    mixGain a1 b rl rn <= mixGain a2 b rl rn := by
  unfold mixGain
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right ha hr) (b * rn)

theorem mixGain_symm_swap (a b rl rn : Int) : mixGain b a rn rl = mixGain a b rl rn := by
  unfold mixGain
  exact Int.add_comm (b * rn) (a * rl)

end SaginUavLosPartition
