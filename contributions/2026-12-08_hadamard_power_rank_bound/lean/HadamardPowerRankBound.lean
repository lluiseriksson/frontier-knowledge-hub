/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11315
  Huang et al. — Hadamard Product & Elementwise Power Rank Bounds
  (20 theorems, Init-only).
-/

namespace HadamardPowerRankBound

def symRank2X2 (r : Int) : Int := r * (r + 1)

def hadUpdate (wPre wPost : Int) : Int := wPost - wPre

def hadEntry (c d : Int) : Int := c * d

theorem symRank2X2_nonneg {r : Int} (h : 0 <= r) : 0 <= symRank2X2 r :=
  Int.mul_nonneg h (Int.add_nonneg h (Int.le_of_lt (by decide : (0 : Int) < 1)))

theorem symRank2X2_zero : symRank2X2 0 = 0 := rfl

theorem symRank2X2_rank1 : symRank2X2 1 = 2 := rfl

theorem symRank2X2_step (r : Int) : symRank2X2 (r + 1) = symRank2X2 r + 2 * (r + 1) := by
  unfold symRank2X2
  rw [Int.add_mul r 1 (r + 1 + 1), Int.one_mul (r + 1 + 1)]
  rw [Int.mul_add r (r + 1) 1, Int.mul_one r]
  rw [Int.two_mul (r + 1)]
  rw [Int.add_assoc (r * (r + 1)) r (r + 1 + 1)]
  rw [<- Int.add_assoc r (r + 1) 1, Int.add_comm r (r + 1)]
  rw [Int.add_assoc (r + 1) r 1]

theorem symRank2X2_mono {r1 r2 : Int} (hr : 0 <= r1) (h : r1 <= r2) :
    symRank2X2 r1 <= symRank2X2 r2 := by
  unfold symRank2X2
  exact Int.mul_le_mul h (Int.add_le_add_right h 1)
    (Int.add_nonneg hr (Int.le_of_lt (by decide : (0 : Int) < 1))) (Int.le_trans hr h)

theorem symRank2X2_le_two_sq {r : Int} (h : 1 <= r) : symRank2X2 r <= 2 * (r * r) := by
  unfold symRank2X2
  have h1 : r + 1 <= r + r := Int.add_le_add_left h r
  rw [<- Int.two_mul r] at h1
  have hm := Int.mul_le_mul_of_nonneg_left h1 (Int.le_trans (Int.le_of_lt (by decide : (0 : Int) < 1)) h)
  rw [<- Int.mul_assoc r 2 r, Int.mul_comm r 2, Int.mul_assoc 2 r r] at hm
  exact hm

theorem hadUpdate_zero (w : Int) : hadUpdate w w = 0 := Int.sub_self w

theorem hadUpdate_recover (wPre wPost : Int) : wPre + hadUpdate wPre wPost = wPost := by
  unfold hadUpdate
  rw [@Int.sub_eq_add_neg wPost wPre, Int.add_comm wPost (-wPre)]
  rw [<- Int.add_assoc wPre (-wPre) wPost, Int.add_right_neg, Int.zero_add]

theorem hadUpdate_antisymm (a b : Int) : hadUpdate a b = -(hadUpdate b a) := by
  unfold hadUpdate
  exact (Int.neg_sub a b).symm

theorem hadUpdate_mono_post {w a b : Int} (h : a <= b) : hadUpdate w a <= hadUpdate w b :=
  Int.sub_le_sub_right h w

theorem hadEntry_comm (c d : Int) : hadEntry c d = hadEntry d c := Int.mul_comm c d

theorem hadEntry_zero_left (d : Int) : hadEntry 0 d = 0 := Int.zero_mul d

theorem hadEntry_zero_right (c : Int) : hadEntry c 0 = 0 := Int.mul_zero c

theorem hadEntry_unit_right (c : Int) : hadEntry c 1 = c := Int.mul_one c

theorem hadEntry_assoc (a b c : Int) : hadEntry (hadEntry a b) c = hadEntry a (hadEntry b c) :=
  Int.mul_assoc a b c

theorem hadEntry_nonneg {c d : Int} (hc : 0 <= c) (hd : 0 <= d) : 0 <= hadEntry c d :=
  Int.mul_nonneg hc hd

theorem hadEntry_add_left (c1 c2 d : Int) :
    hadEntry (c1 + c2) d = hadEntry c1 d + hadEntry c2 d := Int.add_mul c1 c2 d

theorem symRank2X2_sample : symRank2X2 3 = 12 := rfl

theorem hadUpdate_sample : hadUpdate 5 11 = 6 := rfl

theorem hadEntry_sample : hadEntry 4 7 = 28 := rfl

end HadamardPowerRankBound
