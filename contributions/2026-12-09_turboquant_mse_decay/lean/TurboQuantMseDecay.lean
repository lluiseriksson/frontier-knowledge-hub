/-
  arXiv:2612.10893 — TurboQuant 4^b MSE Contraction & Pruned Storage Budget Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace TurboQuantMseDecay

def pow4 (b : Nat) : Int :=
  match b with
  | 0 => 1
  | k + 1 => 4 * pow4 k

def quantGain (c : Int) (b : Nat) : Int := c * pow4 b

def mseScaled (dMse : Int) (b : Nat) : Int := dMse * pow4 b

def storageUsed (n1 b1 n2 b2 : Int) : Int := n1 * b1 + n2 * b2

def storageSlack (sMax used : Int) : Int := sMax - used

theorem pow4_zero : pow4 0 = 1 := rfl

theorem pow4_succ (b : Nat) : pow4 (b + 1) = 4 * pow4 b := rfl

theorem pow4_pos (b : Nat) : 0 < pow4 b := by
  induction b with
  | zero => exact (by decide : (0 : Int) < 1)
  | succ k ih => exact Int.mul_pos (by decide : (0 : Int) < 4) ih

theorem pow4_ge_one (b : Nat) : 1 <= pow4 b := by
  induction b with
  | zero => exact Int.le_refl 1
  | succ k ih =>
    have h := Int.mul_le_mul_of_nonneg_left ih (by decide : (0 : Int) <= 4)
    rw [Int.mul_one] at h
    exact Int.le_trans (by decide : (1 : Int) <= 4) h

theorem pow4_step_le (b : Nat) : pow4 b <= pow4 (b + 1) := by
  rw [pow4_succ, Int.mul_comm 4 (pow4 b)]
  have hp := Int.le_of_lt (pow4_pos b)
  have h := Int.mul_le_mul_of_nonneg_left (by decide : (1 : Int) <= 4) hp
  rw [Int.mul_one] at h
  exact h

theorem pow4_mono {b1 b2 : Nat} (h : b1 <= b2) : pow4 b1 <= pow4 b2 := by
  induction h with
  | refl => exact Int.le_refl (pow4 b1)
  | step _ ih => exact Int.le_trans ih (pow4_step_le _)

theorem quantGain_nonneg {c : Int} (hc : 0 <= c) (b : Nat) : 0 <= quantGain c b :=
  Int.mul_nonneg hc (Int.le_of_lt (pow4_pos b))

theorem quantGain_step (c : Int) (b : Nat) : quantGain c (b + 1) = 4 * quantGain c b := by
  unfold quantGain
  rw [pow4_succ, <- Int.mul_assoc c 4 (pow4 b), Int.mul_comm c 4, Int.mul_assoc 4 c (pow4 b)]

theorem quantGain_mono_b {c : Int} (hc : 0 <= c) {b1 b2 : Nat} (hb : b1 <= b2) :
    quantGain c b1 <= quantGain c b2 :=
  Int.mul_le_mul_of_nonneg_left (pow4_mono hb) hc

theorem mseScaled_zero_err (b : Nat) : mseScaled 0 b = 0 := by
  unfold mseScaled
  rw [Int.zero_mul]

theorem mseScaled_nonneg {dMse : Int} (hd : 0 <= dMse) (b : Nat) : 0 <= mseScaled dMse b :=
  Int.mul_nonneg hd (Int.le_of_lt (pow4_pos b))

theorem mseScaled_mono_err {d1 d2 : Int} (hd : d1 <= d2) (b : Nat) :
    mseScaled d1 b <= mseScaled d2 b :=
  Int.mul_le_mul_of_nonneg_right hd (Int.le_of_lt (pow4_pos b))

theorem turboquant_bound_step {dNext dCurr c : Int} {b : Nat}
    (hStep : 4 * dNext <= dCurr) (hCurr : dCurr * pow4 b <= c) :
    dNext * pow4 (b + 1) <= c := by
  rw [pow4_succ, <- Int.mul_assoc dNext 4 (pow4 b), Int.mul_comm dNext 4]
  exact Int.le_trans (Int.mul_le_mul_of_nonneg_right hStep (Int.le_of_lt (pow4_pos b))) hCurr

theorem storageUsed_nonneg {n1 b1 n2 b2 : Int}
    (hn1 : 0 <= n1) (hb1 : 0 <= b1) (hn2 : 0 <= n2) (hb2 : 0 <= b2) :
    0 <= storageUsed n1 b1 n2 b2 :=
  Int.add_nonneg (Int.mul_nonneg hn1 hb1) (Int.mul_nonneg hn2 hb2)

theorem storageUsed_pruned_layer1 (n2 b2 : Int) : storageUsed 0 0 n2 b2 = n2 * b2 := by
  unfold storageUsed
  rw [Int.mul_zero, Int.zero_add]

theorem storageUsed_mono_bits {n1 b1a b1b n2 b2 : Int} (hn1 : 0 <= n1) (hb : b1a <= b1b) :
    storageUsed n1 b1a n2 b2 <= storageUsed n1 b1b n2 b2 := by
  unfold storageUsed
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hb hn1) (n2 * b2)

theorem storageUsed_scale_width (k n1 b1 n2 b2 : Int) :
    storageUsed n1 (k * b1) n2 (k * b2) = k * storageUsed n1 b1 n2 b2 := by
  unfold storageUsed
  rw [<- Int.mul_assoc n1 k b1, Int.mul_comm n1 k, Int.mul_assoc k n1 b1]
  rw [<- Int.mul_assoc n2 k b2, Int.mul_comm n2 k, Int.mul_assoc k n2 b2]
  rw [<- Int.mul_add k (n1 * b1) (n2 * b2)]

theorem storageSlack_nonneg {sMax used : Int} (h : used <= sMax) :
    0 <= storageSlack sMax used :=
  Int.sub_nonneg_of_le h

theorem storageSlack_tight (sMax : Int) : storageSlack sMax sMax = 0 := Int.sub_self sMax

theorem storageSlack_anti_used {sMax u1 u2 : Int} (h : u1 <= u2) :
    storageSlack sMax u2 <= storageSlack sMax u1 := by
  unfold storageSlack
  rw [@Int.sub_eq_add_neg sMax u2, @Int.sub_eq_add_neg sMax u1]
  exact Int.add_le_add_left (Int.neg_le_neg h) sMax

end TurboQuantMseDecay
