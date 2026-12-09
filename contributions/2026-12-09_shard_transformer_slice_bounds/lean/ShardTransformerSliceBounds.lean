/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11081
  Kalra et al. — SHARD Sub-Transformer Slice Complexity & KD Loss Bounds
  (20 theorems, Init-only).
-/

namespace ShardTransformerSliceBounds

def qkvSlice (h d : Int) : Int := 3 * h * d

def mlpSlice (d m : Int) : Int := 2 * d * m

def kdLoss (u a ce kd : Int) : Int := (u - a) * ce + a * kd

theorem qkvSlice_nonneg {h d : Int} (hh : 0 <= h) (hd : 0 <= d) : 0 <= qkvSlice h d :=
  Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 3) hh) hd

theorem mlpSlice_nonneg {d m : Int} (hd : 0 <= d) (hm : 0 <= m) : 0 <= mlpSlice d m :=
  Int.mul_nonneg (Int.mul_nonneg (by decide : (0 : Int) <= 2) hd) hm

theorem qkvSlice_mono_d {h d1 d2 : Int} (hh : 0 <= h) (hd : d1 <= d2) :
    qkvSlice h d1 <= qkvSlice h d2 := by
  unfold qkvSlice
  exact Int.mul_le_mul_of_nonneg_left hd (Int.mul_nonneg (by decide : (0 : Int) <= 3) hh)

theorem mlpSlice_mono_both {d1 d2 m1 m2 : Int} (hd1 : 0 <= d1) (hm1 : 0 <= m1) (hd : d1 <= d2) (hm : m1 <= m2) :
    mlpSlice d1 m1 <= mlpSlice d2 m2 := by
  unfold mlpSlice
  have hd2 : 0 <= d2 := Int.le_trans hd1 hd
  have hm2 : 0 <= m2 := Int.le_trans hm1 hm
  have hdm : d1 * m1 <= d2 * m2 := Int.mul_le_mul hd hm hm1 hd2
  rw [Int.mul_assoc 2 d1 m1, Int.mul_assoc 2 d2 m2]
  exact Int.mul_le_mul_of_nonneg_left hdm (by decide : (0 : Int) <= 2)

theorem qkvSlice_zero_d (h : Int) : qkvSlice h 0 = 0 := by
  unfold qkvSlice
  exact Int.mul_zero (3 * h)

theorem mlpSlice_zero_m (d : Int) : mlpSlice d 0 = 0 := by
  unfold mlpSlice
  exact Int.mul_zero (2 * d)

theorem mlpSlice_split (d1 d2 m : Int) :
    mlpSlice (d1 + d2) m = mlpSlice d1 m + mlpSlice d2 m := by
  unfold mlpSlice
  rw [Int.mul_add 2 d1 d2, Int.add_mul (2 * d1) (2 * d2) m]

theorem qkvSlice_split (h d1 d2 : Int) :
    qkvSlice h (d1 + d2) = qkvSlice h d1 + qkvSlice h d2 := by
  unfold qkvSlice
  exact Int.mul_add (3 * h) d1 d2

theorem kdLoss_zero_a (u ce kd : Int) : kdLoss u 0 ce kd = u * ce := by
  unfold kdLoss
  rw [Int.sub_zero, Int.zero_mul, Int.add_zero]

theorem kdLoss_full_a (u ce kd : Int) : kdLoss u u ce kd = u * kd := by
  unfold kdLoss
  rw [Int.sub_self, Int.zero_mul, Int.zero_add]

theorem kdLoss_equal (u a v : Int) : kdLoss u a v v = u * v := by
  unfold kdLoss
  rw [<- Int.add_mul (u - a) a v, Int.sub_add_cancel]

theorem kdLoss_shift_eq (u a ce kd : Int) : kdLoss u a ce kd = u * ce + a * (kd - ce) := by
  unfold kdLoss
  rw [Int.sub_mul u a ce, Int.mul_sub a kd ce]
  rw [@Int.sub_eq_add_neg (u * ce) (a * ce), @Int.sub_eq_add_neg (a * kd) (a * ce)]
  rw [Int.add_assoc (u * ce) (-(a * ce)) (a * kd), Int.add_comm (-(a * ce)) (a * kd)]

theorem kdLoss_ge_ce {u a ce kd : Int} (ha : 0 <= a) (hcd : ce <= kd) : u * ce <= kdLoss u a ce kd := by
  rw [kdLoss_shift_eq]
  have h1 := Int.add_le_add_left (Int.mul_nonneg ha (Int.sub_nonneg_of_le hcd)) (u * ce)
  rw [Int.add_zero] at h1
  exact h1

theorem kdLoss_le_kd {u a ce kd : Int} (hau : a <= u) (hcd : ce <= kd) : kdLoss u a ce kd <= u * kd := by
  unfold kdLoss
  have heq : u * kd = (u - a) * kd + a * kd := by
    rw [<- Int.add_mul (u - a) a kd, Int.sub_add_cancel]
  rw [heq]
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hcd (Int.sub_nonneg_of_le hau)) (a * kd)

theorem kdLoss_nonneg {u a ce kd : Int} (ha : 0 <= a) (hau : a <= u) (hce : 0 <= ce) (hkd : 0 <= kd) :
    0 <= kdLoss u a ce kd := by
  unfold kdLoss
  exact Int.add_nonneg (Int.mul_nonneg (Int.sub_nonneg_of_le hau) hce) (Int.mul_nonneg ha hkd)

theorem kdLoss_mono_a {u a1 a2 ce kd : Int} (ha : a1 <= a2) (hcd : ce <= kd) :
    kdLoss u a1 ce kd <= kdLoss u a2 ce kd := by
  rw [kdLoss_shift_eq u a1 ce kd, kdLoss_shift_eq u a2 ce kd]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right ha (Int.sub_nonneg_of_le hcd)) (u * ce)

theorem kdLoss_mono_ce {u a c1 c2 kd : Int} (hau : a <= u) (hc : c1 <= c2) :
    kdLoss u a c1 kd <= kdLoss u a c2 kd := by
  unfold kdLoss
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hc (Int.sub_nonneg_of_le hau)) (a * kd)

theorem kdLoss_mono_kd {u a ce k1 k2 : Int} (ha : 0 <= a) (hk : k1 <= k2) :
    kdLoss u a ce k1 <= kdLoss u a ce k2 := by
  unfold kdLoss
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hk ha) ((u - a) * ce)

theorem kdLoss_scale (c u a ce kd : Int) : kdLoss u a (c * ce) (c * kd) = c * kdLoss u a ce kd := by
  unfold kdLoss
  rw [<- Int.mul_assoc (u - a) c ce, Int.mul_comm (u - a) c, Int.mul_assoc c (u - a) ce]
  rw [<- Int.mul_assoc a c kd, Int.mul_comm a c, Int.mul_assoc c a kd]
  rw [<- Int.mul_add c ((u - a) * ce) (a * kd)]

theorem kdLoss_reflect (u a ce kd : Int) : kdLoss u (u - a) kd ce = kdLoss u a ce kd := by
  unfold kdLoss
  have h : u - (u - a) = a := by
    rw [@Int.sub_eq_add_neg u (u - a), @Int.sub_eq_add_neg u a, @Int.neg_add u (-a), Int.neg_neg]
    rw [<- Int.add_assoc u (-u) a, Int.add_right_neg, Int.zero_add]
  rw [h, Int.add_comm (a * kd) ((u - a) * ce)]

end ShardTransformerSliceBounds
