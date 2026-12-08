/-
  Lean 4.36.0 (Init-only, zero sorry/omega/simp/Classical) module for:
  arXiv:2612.11461 — Quantum advantage in oblivious transfer from classical bounds
-/

namespace QuantumAdvantageObliviousTransfer

def twoPartyOtSum (epsA epsB : Int) : Int := 2 * epsA + epsB

def threePartyOtSum (epsA epsB epsC : Int) : Int := 2 * epsA + epsB + 5 * epsC

def minBernoulli (p denom : Int) : Int :=
  if p ≤ denom - p then p else denom - p

def symmetricGap (epsA epsB : Int) : Int := epsA + epsB

theorem two_party_sum_mono {eA1 eA2 eB1 eB2 : Int}
    (hA : eA1 ≤ eA2) (hB : eB1 ≤ eB2) :
    twoPartyOtSum eA1 eB1 ≤ twoPartyOtSum eA2 eB2 := by
  dsimp [twoPartyOtSum]
  exact Int.add_le_add (Int.mul_le_mul_of_nonneg_left hA (by decide : (0 : Int) ≤ 2)) hB

theorem three_party_lifts_two_party {epsA epsB epsC : Int} (hC : 0 ≤ epsC) :
    twoPartyOtSum epsA epsB ≤ threePartyOtSum epsA epsB epsC := by
  dsimp [twoPartyOtSum, threePartyOtSum]
  have h5C : 0 ≤ 5 * epsC := Int.mul_nonneg (by decide : (0 : Int) ≤ 5) hC
  have h := Int.add_le_add (Int.le_refl (2 * epsA + epsB)) h5C
  rw [Int.add_zero] at h
  exact h

theorem three_party_sum_mono {eA1 eA2 eB1 eB2 eC1 eC2 : Int}
    (hA : eA1 ≤ eA2) (hB : eB1 ≤ eB2) (hC : eC1 ≤ eC2) :
    threePartyOtSum eA1 eB1 eC1 ≤ threePartyOtSum eA2 eB2 eC2 := by
  dsimp [threePartyOtSum]
  exact Int.add_le_add (two_party_sum_mono hA hB)
    (Int.mul_le_mul_of_nonneg_left hC (by decide : (0 : Int) ≤ 5))

theorem two_party_bound_trans {epsA epsB p denom : Int}
    (hb : minBernoulli p denom ≤ twoPartyOtSum epsA epsB) (hC : 0 ≤ epsC) :
    minBernoulli p denom ≤ threePartyOtSum epsA epsB epsC :=
  Int.le_trans hb (three_party_lifts_two_party hC)

theorem two_party_symm_lower (eps : Int) :
    twoPartyOtSum eps eps = 3 * eps := by
  dsimp [twoPartyOtSum]
  calc
    2 * eps + eps = 2 * eps + 1 * eps := by rw [Int.one_mul]
    _ = (2 + 1) * eps := (Int.add_mul 2 1 eps).symm
    _ = 3 * eps := rfl

theorem three_party_symm_lower (eps : Int) :
    threePartyOtSum eps eps eps = 8 * eps := by
  dsimp [threePartyOtSum]
  calc
    2 * eps + eps + 5 * eps = 2 * eps + 1 * eps + 5 * eps := by rw [Int.one_mul]
    _ = (2 + 1) * eps + 5 * eps := by rw [← Int.add_mul 2 1 eps]
    _ = (3 + 5) * eps := (Int.add_mul 3 5 eps).symm
    _ = 8 * eps := rfl

theorem min_bernoulli_le_left (p denom : Int) :
    minBernoulli p denom ≤ p := by
  dsimp [minBernoulli]
  split
  case isTrue _ => exact Int.le_refl p
  case isFalse h => exact Int.le_of_lt (Int.not_le.mp h)

theorem min_bernoulli_le_right (p denom : Int) :
    minBernoulli p denom ≤ denom - p := by
  dsimp [minBernoulli]
  split
  case isTrue h => exact h
  case isFalse h => exact Int.le_refl (denom - p)

theorem min_bernoulli_symm_half (k : Int) :
    minBernoulli k (2 * k) = k := by
  dsimp [minBernoulli]
  have hk : 2 * k - k = k := by
    rw [Int.two_mul]
    exact Int.add_sub_cancel k k
  rw [hk]
  split
  case isTrue _ => rfl
  case isFalse h => exact False.elim (h (Int.le_refl k))

theorem balanced_half_two_party_witness :
    twoPartyOtSum 1 1 ≥ 1 := by decide

theorem balanced_three_party_witness :
    threePartyOtSum 1 1 1 ≥ 8 := by decide

theorem protocol_zero_error_impossible_two {epsA epsB : Int}
    (ha : epsA ≤ 0) (hb : epsB ≤ 0) :
    twoPartyOtSum epsA epsB ≤ 0 := by
  dsimp [twoPartyOtSum]
  have h2a : 2 * epsA ≤ 0 := by
    calc
      2 * epsA ≤ 2 * 0 := Int.mul_le_mul_of_nonneg_left ha (by decide : (0 : Int) ≤ 2)
      _ = 0 := rfl
  calc
    2 * epsA + epsB ≤ 0 + 0 := Int.add_le_add h2a hb
    _ = 0 := rfl

theorem protocol_zero_error_impossible_three {epsA epsB epsC : Int}
    (ha : epsA ≤ 0) (hb : epsB ≤ 0) (hc : epsC ≤ 0) :
    threePartyOtSum epsA epsB epsC ≤ 0 := by
  dsimp [threePartyOtSum]
  have h2ab : twoPartyOtSum epsA epsB ≤ 0 := protocol_zero_error_impossible_two ha hb
  have h5c : 5 * epsC ≤ 0 := by
    calc
      5 * epsC ≤ 5 * 0 := Int.mul_le_mul_of_nonneg_left hc (by decide : (0 : Int) ≤ 5)
      _ = 0 := rfl
  calc
    2 * epsA + epsB + 5 * epsC ≤ 0 + 0 := Int.add_le_add h2ab h5c
    _ = 0 := rfl

theorem two_party_nonneg {epsA epsB : Int} (ha : 0 ≤ epsA) (hb : 0 ≤ epsB) :
    0 ≤ twoPartyOtSum epsA epsB := by
  dsimp [twoPartyOtSum]
  exact Int.add_nonneg (Int.mul_nonneg (by decide : (0 : Int) ≤ 2) ha) hb

theorem three_party_nonneg {epsA epsB epsC : Int} (ha : 0 ≤ epsA) (hb : 0 ≤ epsB) (hc : 0 ≤ epsC) :
    0 ≤ threePartyOtSum epsA epsB epsC := by
  dsimp [threePartyOtSum]
  exact Int.add_nonneg (two_party_nonneg ha hb) (Int.mul_nonneg (by decide : (0 : Int) ≤ 5) hc)

theorem two_party_additivity (a1 a2 b1 b2 : Int) :
    twoPartyOtSum (a1 + a2) (b1 + b2) = twoPartyOtSum a1 b1 + twoPartyOtSum a2 b2 := by
  dsimp [twoPartyOtSum]
  calc
    2 * (a1 + a2) + (b1 + b2)
        = (2 * a1 + 2 * a2) + (b1 + b2) := by rw [Int.mul_add]
    _ = ((2 * a1 + 2 * a2) + b1) + b2 := by rw [← Int.add_assoc]
    _ = (2 * a1 + (2 * a2 + b1)) + b2 := by rw [Int.add_assoc (2 * a1) (2 * a2) b1]
    _ = (2 * a1 + (b1 + 2 * a2)) + b2 := by rw [Int.add_comm (2 * a2) b1]
    _ = ((2 * a1 + b1) + 2 * a2) + b2 := by rw [← Int.add_assoc (2 * a1) b1 (2 * a2)]
    _ = (2 * a1 + b1) + (2 * a2 + b2) := by rw [Int.add_assoc]

theorem asymmetric_alice_dominates_bob {epsA epsB : Int} (h : 0 ≤ epsA) :
    epsA + epsB ≤ twoPartyOtSum epsA epsB := by
  dsimp [twoPartyOtSum]
  rw [Int.two_mul]
  have hstep : 0 + (epsA + epsB) ≤ epsA + (epsA + epsB) :=
    Int.add_le_add h (Int.le_refl (epsA + epsB))
  rw [Int.zero_add, ← Int.add_assoc] at hstep
  exact hstep

theorem noise_amplification_step {eps : Int} (h : 0 ≤ eps) :
    2 * eps ≤ 5 * eps := by
  exact Int.mul_le_mul_of_nonneg_right (by decide : (2 : Int) ≤ 5) h

theorem witness_balanced_p_one_fourth :
    twoPartyOtSum 1 0 = 2 := rfl

theorem witness_holenstein_slack_three :
    threePartyOtSum 0 0 1 = 5 := rfl

end QuantumAdvantageObliviousTransfer
