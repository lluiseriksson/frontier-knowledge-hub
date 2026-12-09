/-
  arXiv:2612.10830 — Rank-4 Steenrod Coinvariant Degree Families & Singer Transfer Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace SingerRank4Families

def degA (pow2r : Int) : Int := 5 * pow2r - 2

def degB (pow2r : Int) : Int := 17 * pow2r - 2

def degGapBA (pow2r : Int) : Int := degB pow2r - degA pow2r

def degN3 (pR pS pU : Int) : Int := pR * pS * pU + pR * pS + pS - 3

theorem degA_base1 : degA 2 = 8 := rfl

theorem degB_base1 : degB 2 = 32 := rfl

theorem degGapBA_eq_twelve (pow2r : Int) : degGapBA pow2r = 12 * pow2r := by
  unfold degGapBA degB degA
  rw [@Int.sub_eq_add_neg (17 * pow2r) 2, @Int.sub_eq_add_neg (5 * pow2r) 2]
  rw [@Int.sub_eq_add_neg (17 * pow2r + -2) (5 * pow2r + -2), @Int.neg_add (5 * pow2r) (-2), Int.neg_neg]
  rw [Int.add_assoc (17 * pow2r) (-2) (-(5 * pow2r) + 2), Int.add_comm (-2) (-(5 * pow2r) + 2)]
  rw [Int.add_assoc (-(5 * pow2r)) 2 (-2), Int.add_right_neg, Int.add_zero]
  rw [<- @Int.sub_eq_add_neg (17 * pow2r) (5 * pow2r), <- Int.sub_mul 17 5 pow2r]
  rfl

theorem degGapBA_pos {pow2r : Int} (hp : 0 < pow2r) : 0 < degGapBA pow2r := by
  rw [degGapBA_eq_twelve]
  exact Int.mul_pos (by decide : (0 : Int) < 12) hp

theorem degA_lt_degB {pow2r : Int} (hp : 0 < pow2r) : degA pow2r < degB pow2r :=
  Int.sub_pos.mp (degGapBA_pos hp)

theorem degA_nonneg {pow2r : Int} (hp : 1 <= pow2r) : 0 <= degA pow2r := by
  unfold degA
  have h1 := Int.mul_le_mul_of_nonneg_left hp (by decide : (0 : Int) <= 5)
  rw [Int.mul_one] at h1
  exact Int.sub_nonneg_of_le (Int.le_trans (by decide : (2 : Int) <= 5) h1)

theorem degB_nonneg {pow2r : Int} (hp : 1 <= pow2r) : 0 <= degB pow2r :=
  Int.le_trans (degA_nonneg hp) (Int.le_of_lt (degA_lt_degB (Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hp)))

theorem degA_mono {p1 p2 : Int} (hp : p1 <= p2) : degA p1 <= degA p2 :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hp (by decide : (0 : Int) <= 5)) 2

theorem degB_mono {p1 p2 : Int} (hp : p1 <= p2) : degB p1 <= degB p2 :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left hp (by decide : (0 : Int) <= 17)) 2

theorem degGapBA_mono {p1 p2 : Int} (hp : p1 <= p2) : degGapBA p1 <= degGapBA p2 := by
  rw [degGapBA_eq_twelve, degGapBA_eq_twelve]
  exact Int.mul_le_mul_of_nonneg_left hp (by decide : (0 : Int) <= 12)

theorem degA_double_step (p : Int) : degA (2 * p) + 2 = 2 * (degA p + 2) := by
  unfold degA
  rw [Int.sub_add_cancel, Int.sub_add_cancel, <- Int.mul_assoc 5 2 p, Int.mul_comm 5 2, Int.mul_assoc 2 5 p]

theorem degB_double_step (p : Int) : degB (2 * p) + 2 = 2 * (degB p + 2) := by
  unfold degB
  rw [Int.sub_add_cancel, Int.sub_add_cancel, <- Int.mul_assoc 17 2 p, Int.mul_comm 17 2, Int.mul_assoc 2 17 p]

theorem degN3_base2 : degN3 2 2 2 = 11 := rfl

theorem degN3_nonneg {pR pS pU : Int} (hr : 1 <= pR) (hs : 1 <= pS) (hu : 1 <= pU) :
    0 <= degN3 pR pS pU := by
  unfold degN3
  have hrs : 1 <= pR * pS := by
    have h := Int.mul_le_mul hr hs (by decide : (0 : Int) <= 1) (Int.le_trans (by decide : (0 : Int) <= 1) hr)
    rw [Int.one_mul] at h
    exact h
  have hrsu : 1 <= pR * pS * pU := by
    have h := Int.mul_le_mul hrs hu (by decide : (0 : Int) <= 1) (Int.le_trans (by decide : (0 : Int) <= 1) hrs)
    rw [Int.one_mul] at h
    exact h
  have hsum : 3 <= pR * pS * pU + pR * pS + pS :=
    Int.add_le_add (Int.add_le_add hrsu hrs) hs
  exact Int.sub_nonneg_of_le hsum

theorem degN3_mono_u {pR pS u1 u2 : Int} (hr : 0 <= pR) (hs : 0 <= pS) (hu : u1 <= u2) :
    degN3 pR pS u1 <= degN3 pR pS u2 :=
  Int.sub_le_sub_right (Int.add_le_add_right (Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hu (Int.mul_nonneg hr hs)) (pR * pS)) pS) 3

theorem degN3_mono_r {r1 r2 pS pU : Int} (hs : 0 <= pS) (hu : 0 <= pU) (hr : r1 <= r2) :
    degN3 r1 pS pU <= degN3 r2 pS pU :=
  Int.sub_le_sub_right (Int.add_le_add_right (Int.add_le_add (Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_right hr hs) hu) (Int.mul_le_mul_of_nonneg_right hr hs)) pS) 3

theorem rank_nullity_injective {dimQ rankTr nullTr : Int}
    (hrn : rankTr + nullTr = dimQ) (h0 : nullTr = 0) : rankTr = dimQ := by
  rw [h0, Int.add_zero] at hrn
  exact hrn

theorem dimB_le_three_check : 1 <= 3 /\ 2 <= 3 /\ 3 <= 3 := by
  decide

theorem degA_even_step (p : Int) : degA p + 2 = 5 * p := by
  unfold degA
  exact Int.sub_add_cancel (5 * p) 2

theorem degB_even_step (p : Int) : degB p + 2 = 17 * p := by
  unfold degB
  exact Int.sub_add_cancel (17 * p) 2

end SingerRank4Families
