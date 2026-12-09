/-
  arXiv:2612.10920 — MemMESC Schema-Novelty Reward Composition & Top-K Retrieval Mass
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MemMescSchemaReward

def mescReward (lamE rE lamN rN : Int) : Int := lamE * rE + lamN * rN

def attnVal2 (w1 w2 v1 v2 : Int) : Int := w1 * v1 + w2 * v2

def topKSlack (pPrime k : Int) : Int := pPrime - k

theorem mescReward_nonneg {lamE rE lamN rN : Int}
    (hle : 0 <= lamE) (hre : 0 <= rE) (hln : 0 <= lamN) (hrn : 0 <= rN) :
    0 <= mescReward lamE rE lamN rN :=
  Int.add_nonneg (Int.mul_nonneg hle hre) (Int.mul_nonneg hln hrn)

theorem mescReward_zero_novel (lamE rE rN : Int) :
    mescReward lamE rE 0 rN = lamE * rE := by
  unfold mescReward
  rw [Int.zero_mul, Int.add_zero]

theorem mescReward_zero_esm (rE lamN rN : Int) :
    mescReward 0 rE lamN rN = lamN * rN := by
  unfold mescReward
  rw [Int.zero_mul, Int.zero_add]

theorem mescReward_zero_all : mescReward 0 0 0 0 = 0 := rfl

theorem mescReward_ge_esm {lamE rE lamN rN : Int} (hln : 0 <= lamN) (hrn : 0 <= rN) :
    lamE * rE <= mescReward lamE rE lamN rN := by
  unfold mescReward
  have h := Int.add_le_add_left (Int.mul_nonneg hln hrn) (lamE * rE)
  rw [Int.add_zero] at h
  exact h

theorem mescReward_ge_novel {lamE rE lamN rN : Int} (hle : 0 <= lamE) (hre : 0 <= rE) :
    lamN * rN <= mescReward lamE rE lamN rN := by
  unfold mescReward
  have h := Int.add_le_add_right (Int.mul_nonneg hle hre) (lamN * rN)
  rw [Int.zero_add] at h
  exact h

theorem mescReward_mono_re {lamE r1 r2 lamN rN : Int} (hle : 0 <= lamE) (hr : r1 <= r2) :
    mescReward lamE r1 lamN rN <= mescReward lamE r2 lamN rN := by
  unfold mescReward
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hr hle) (lamN * rN)

theorem mescReward_mono_rn {lamE rE lamN r1 r2 : Int} (hln : 0 <= lamN) (hr : r1 <= r2) :
    mescReward lamE rE lamN r1 <= mescReward lamE rE lamN r2 := by
  unfold mescReward
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hr hln) (lamE * rE)

theorem mescReward_ge_min {lo lamE rE lamN rN : Int}
    (hle : 0 <= lamE) (hln : 0 <= lamN) (he : lo <= rE) (hn : lo <= rN) :
    (lamE + lamN) * lo <= mescReward lamE rE lamN rN := by
  unfold mescReward
  rw [Int.add_mul lamE lamN lo]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left he hle) (Int.mul_le_mul_of_nonneg_left hn hln)

theorem mescReward_le_max {hi lamE rE lamN rN : Int}
    (hle : 0 <= lamE) (hln : 0 <= lamN) (he : rE <= hi) (hn : rN <= hi) :
    mescReward lamE rE lamN rN <= (lamE + lamN) * hi := by
  unfold mescReward
  rw [Int.add_mul lamE lamN hi]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left he hle) (Int.mul_le_mul_of_nonneg_left hn hln)

theorem mescReward_scale_weights (c lamE rE lamN rN : Int) :
    mescReward (c * lamE) rE (c * lamN) rN = c * mescReward lamE rE lamN rN := by
  unfold mescReward
  rw [Int.mul_assoc c lamE rE, Int.mul_assoc c lamN rN, <- Int.mul_add c (lamE * rE) (lamN * rN)]

theorem mescReward_swap (lamE rE lamN rN : Int) :
    mescReward lamN rN lamE rE = mescReward lamE rE lamN rN := by
  unfold mescReward
  rw [Int.add_comm (lamN * rN) (lamE * rE)]

theorem attnVal2_const (w1 w2 v : Int) : attnVal2 w1 w2 v v = (w1 + w2) * v := by
  unfold attnVal2
  rw [<- Int.add_mul w1 w2 v]

theorem attnVal2_shift (w1 w2 v1 v2 c : Int) :
    attnVal2 w1 w2 (v1 + c) (v2 + c) = attnVal2 w1 w2 v1 v2 + (w1 + w2) * c := by
  unfold attnVal2
  rw [Int.mul_add w1 v1 c, Int.mul_add w2 v2 c, Int.add_mul w1 w2 c]
  rw [Int.add_assoc (w1 * v1) (w1 * c) (w2 * v2 + w2 * c)]
  rw [Int.add_comm (w1 * c) (w2 * v2 + w2 * c), Int.add_assoc (w2 * v2) (w2 * c) (w1 * c)]
  rw [Int.add_comm (w2 * c) (w1 * c), <- Int.add_assoc (w1 * v1) (w2 * v2) (w1 * c + w2 * c)]

theorem attnVal2_ge_min {lo w1 w2 v1 v2 : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (h1 : lo <= v1) (h2 : lo <= v2) :
    (w1 + w2) * lo <= attnVal2 w1 w2 v1 v2 := by
  unfold attnVal2
  rw [Int.add_mul w1 w2 lo]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hw1) (Int.mul_le_mul_of_nonneg_left h2 hw2)

theorem attnVal2_le_max {hi w1 w2 v1 v2 : Int}
    (hw1 : 0 <= w1) (hw2 : 0 <= w2) (h1 : v1 <= hi) (h2 : v2 <= hi) :
    attnVal2 w1 w2 v1 v2 <= (w1 + w2) * hi := by
  unfold attnVal2
  rw [Int.add_mul w1 w2 hi]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left h1 hw1) (Int.mul_le_mul_of_nonneg_left h2 hw2)

theorem topKSlack_nonneg {pPrime k : Int} (h : k <= pPrime) : 0 <= topKSlack pPrime k :=
  Int.sub_nonneg_of_le h

theorem topKSlack_full (pPrime : Int) : topKSlack pPrime pPrime = 0 :=
  Int.sub_self pPrime

theorem topKSlack_mono_pool {p1 p2 k : Int} (h : p1 <= p2) :
    topKSlack p1 k <= topKSlack p2 k :=
  Int.sub_le_sub_right h k

theorem topKSlack_anti_k {pPrime k1 k2 : Int} (h : k1 <= k2) :
    topKSlack pPrime k2 <= topKSlack pPrime k1 := by
  unfold topKSlack
  rw [@Int.sub_eq_add_neg pPrime k2, @Int.sub_eq_add_neg pPrime k1]
  exact Int.add_le_add_left (Int.neg_le_neg h) pPrime

end MemMescSchemaReward
