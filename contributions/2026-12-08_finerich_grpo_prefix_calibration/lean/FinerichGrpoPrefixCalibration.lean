/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11339
  Zhang et al. — FineRich GRPO Advantage Zero-Sum & OPSD Loss Bounds
  (20 theorems, Init-only).
-/

namespace FinerichGrpoPrefixCalibration

def advNum2 (r1 r2 : Int) : Int := (r1 - r2) + (r2 - r1)

def advDiff3 (r1 r2 r3 : Int) : Int := (3 * r1 - (r1 + r2 + r3)) + (3 * r2 - (r1 + r2 + r3)) + (3 * r3 - (r1 + r2 + r3))

def opsdObj (klSum lam lPref : Int) : Int := klSum + lam * lPref

theorem advNum2_zero (r1 r2 : Int) : advNum2 r1 r2 = 0 := by
  unfold advNum2
  rw [@Int.sub_eq_add_neg r1 r2, @Int.sub_eq_add_neg r2 r1]
  rw [Int.add_assoc r1 (-r2) (r2 + -r1), <- Int.add_assoc (-r2) r2 (-r1), Int.add_left_neg, Int.zero_add, Int.add_right_neg]

theorem advDiff3_zero (r1 r2 r3 : Int) : advDiff3 r1 r2 r3 = 0 := by
  unfold advDiff3
  let s := r1 + r2 + r3
  change (3 * r1 - s) + (3 * r2 - s) + (3 * r3 - s) = 0
  rw [@Int.sub_eq_add_neg (3 * r1) s, @Int.sub_eq_add_neg (3 * r2) s, @Int.sub_eq_add_neg (3 * r3) s]
  have hre : (3 * r1 + -s) + (3 * r2 + -s) + (3 * r3 + -s) = (3 * r1 + 3 * r2 + 3 * r3) + (-s + -s + -s) := by
    rw [Int.add_assoc (3 * r1) (-s) (3 * r2 + -s), Int.add_comm (-s) (3 * r2 + -s), Int.add_assoc (3 * r2) (-s) (-s)]
    rw [<- Int.add_assoc (3 * r1) (3 * r2) (-s + -s), Int.add_assoc (3 * r1 + 3 * r2) (-s + -s) (3 * r3 + -s)]
    rw [Int.add_comm (-s + -s) (3 * r3 + -s), Int.add_assoc (3 * r3) (-s) (-s + -s)]
    rw [<- Int.add_assoc (3 * r1 + 3 * r2) (3 * r3) (-s + (-s + -s)), <- Int.add_assoc (-s) (-s) (-s)]
  rw [hre]
  have hmul : 3 * r1 + 3 * r2 + 3 * r3 = 3 * s := by
    rw [<- Int.mul_add 3 r1 r2, <- Int.mul_add 3 (r1 + r2) r3]
  have hneg3 : -s + -s + -s = -(3 * s) := by
    rw [<- @Int.neg_add s s, <- @Int.neg_add (s + s) s]
    have h2 : s + s = 2 * s := (Int.two_mul s).symm
    have h3 : 2 * s + s = 3 * s := by
      have hd : (2 + 1) * s = 2 * s + 1 * s := Int.add_mul 2 1 s
      rw [Int.one_mul] at hd
      exact hd.symm
    rw [h2, h3]
  rw [hmul, hneg3, Int.add_right_neg]

theorem advNum2_uniform (r : Int) : advNum2 r r = 0 := advNum2_zero r r

theorem advDiff3_uniform (r : Int) : advDiff3 r r r = 0 := advDiff3_zero r r r

theorem opsdObj_nonneg {klSum lam lPref : Int}
    (hk : 0 <= klSum) (hl : 0 <= lam) (hp : 0 <= lPref) :
    0 <= opsdObj klSum lam lPref :=
  Int.add_nonneg hk (Int.mul_nonneg hl hp)

theorem opsdObj_ge_kl {klSum lam lPref : Int} (hl : 0 <= lam) (hp : 0 <= lPref) :
    klSum <= opsdObj klSum lam lPref := by
  unfold opsdObj
  have h := Int.add_le_add_left (Int.mul_nonneg hl hp) klSum
  rw [Int.add_zero] at h
  exact h

theorem opsdObj_ge_prefix {klSum lam lPref : Int} (hk : 0 <= klSum) :
    lam * lPref <= opsdObj klSum lam lPref := by
  unfold opsdObj
  have h := Int.add_le_add_right hk (lam * lPref)
  rw [Int.zero_add] at h
  exact h

theorem opsdObj_no_prefix (klSum lam : Int) : opsdObj klSum lam 0 = klSum := by
  unfold opsdObj
  rw [Int.mul_zero, Int.add_zero]

theorem opsdObj_zero_lam (klSum lPref : Int) : opsdObj klSum 0 lPref = klSum := by
  unfold opsdObj
  rw [Int.zero_mul, Int.add_zero]

theorem opsdObj_zero_kl (lam lPref : Int) : opsdObj 0 lam lPref = lam * lPref := Int.zero_add _

theorem opsdObj_mono_kl {k1 k2 lam lPref : Int} (hk : k1 <= k2) :
    opsdObj k1 lam lPref <= opsdObj k2 lam lPref :=
  Int.add_le_add_right hk (lam * lPref)

theorem opsdObj_mono_lam {klSum l1 l2 lPref : Int} (hl : l1 <= l2) (hp : 0 <= lPref) :
    opsdObj klSum l1 lPref <= opsdObj klSum l2 lPref :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hl hp) klSum

theorem opsdObj_mono_prefix {klSum lam p1 p2 : Int} (hl : 0 <= lam) (hp : p1 <= p2) :
    opsdObj klSum lam p1 <= opsdObj klSum lam p2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hp hl) klSum

theorem opsdObj_add_kl (k1 k2 lam lPref : Int) :
    opsdObj (k1 + k2) lam lPref = k1 + opsdObj k2 lam lPref :=
  Int.add_assoc k1 k2 (lam * lPref)

theorem grpo_centered_diff_antisymm (r1 r2 : Int) : r1 - r2 = -(r2 - r1) :=
  (Int.neg_sub r2 r1).symm

theorem grpo_uniform_gap (r : Int) : r - r = 0 := Int.sub_self r

theorem advNum2_sample : advNum2 5 9 = 0 := rfl

theorem advDiff3_sample : advDiff3 1 4 7 = 0 := rfl

theorem opsdObj_sample : opsdObj 10 2 3 = 16 := rfl

theorem opsdObj_zero_sample : opsdObj 0 2 3 = 6 := rfl

end FinerichGrpoPrefixCalibration
