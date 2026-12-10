-- SatelliteQuantumQNSat.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.09938

namespace SatelliteQuantumQNSat

def timeoutScale2 (dMax tTx : Int) : Int := 6 * (dMax + tTx)

def holdTimeNum (p den d2 tauTo : Int) : Int := p * d2 + (den - p) * tauTo

def wernerSwap4 (wA wB : Int) : Int := 1 + 3 * (wA * wB)

def linkFailProd (qFail nModes : Int) : Int := qFail * nModes

def rateMin (r1 r2 : Int) : Int := if r1 <= r2 then r1 else r2

theorem timeoutScale2_eq_three_times_two (dMax tTx : Int) :
    timeoutScale2 dMax tTx = 3 * (2 * (dMax + tTx)) := by
  dsimp [timeoutScale2]
  rw [← Int.mul_assoc]
  have c6 : (3 : Int) * 2 = 6 := rfl
  rw [c6]

theorem timeoutScale2_nonneg (dMax tTx : Int) (hd : 0 <= dMax) (ht : 0 <= tTx) :
    0 <= timeoutScale2 dMax tTx :=
  Int.mul_nonneg (by decide : (0 : Int) <= 6) (Int.add_nonneg hd ht)

theorem holdTimeNum_ge_d2 (p den d2 tauTo : Int) (hpd : p <= den) (ht : d2 <= tauTo) :
    den * d2 <= holdTimeNum p den d2 tauTo := by
  dsimp [holdTimeNum]
  have h1 : (den - p) * d2 <= (den - p) * tauTo :=
    Int.mul_le_mul_of_nonneg_left ht (Int.sub_nonneg.mpr hpd)
  have ha := Int.add_le_add_left h1 (p * d2)
  have hl : p * d2 + (den - p) * d2 = den * d2 := by
    rw [← Int.add_mul, Int.add_comm p (den - p), Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]
  rw [hl] at ha
  exact ha

theorem holdTimeNum_le_tauTo (p den d2 tauTo : Int) (hp0 : 0 <= p) (ht : d2 <= tauTo) :
    holdTimeNum p den d2 tauTo <= den * tauTo := by
  dsimp [holdTimeNum]
  have h1 : p * d2 <= p * tauTo := Int.mul_le_mul_of_nonneg_left ht hp0
  have ha := Int.add_le_add_right h1 ((den - p) * tauTo)
  have hr : p * tauTo + (den - p) * tauTo = den * tauTo := by
    rw [← Int.add_mul, Int.add_comm p (den - p), Int.sub_eq_add_neg, Int.add_assoc, Int.add_left_neg, Int.add_zero]
  rw [hr] at ha
  exact ha

theorem holdTimeNum_at_p_zero (den d2 tauTo : Int) :
    holdTimeNum 0 den d2 tauTo = den * tauTo := by
  dsimp [holdTimeNum]
  rw [Int.zero_mul, Int.sub_zero, Int.zero_add]

theorem holdTimeNum_at_p_den (den d2 tauTo : Int) :
    holdTimeNum den den d2 tauTo = den * d2 := by
  dsimp [holdTimeNum]
  rw [Int.sub_self, Int.zero_mul, Int.add_zero]

theorem wernerSwap4_symm (wA wB : Int) :
    wernerSwap4 wB wA = wernerSwap4 wA wB := by
  dsimp [wernerSwap4]
  rw [Int.mul_comm wB wA]

theorem wernerSwap4_monotone (wA w1 w2 : Int) (hA : 0 <= wA) (hw : w1 <= w2) :
    wernerSwap4 wA w1 <= wernerSwap4 wA w2 := by
  dsimp [wernerSwap4]
  exact Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left (Int.mul_le_mul_of_nonneg_left hw hA) (by decide : (0 : Int) <= 3)) 1

theorem wernerSwap4_depolarized_left (wB : Int) :
    wernerSwap4 0 wB = 1 := by
  dsimp [wernerSwap4]
  rw [Int.zero_mul, Int.mul_zero, Int.add_zero]

theorem wernerSwap4_max_unit : wernerSwap4 1 1 = 4 := rfl

theorem rateMin_le_left (r1 r2 : Int) : rateMin r1 r2 <= r1 := by
  dsimp [rateMin]
  split
  · exact Int.le_refl r1
  · next hn => exact Int.le_of_lt (Int.lt_of_not_ge hn)

theorem rateMin_le_right (r1 r2 : Int) : rateMin r1 r2 <= r2 := by
  dsimp [rateMin]
  split
  · next h => exact h
  · exact Int.le_refl r2

theorem rateMin_greatest (c r1 r2 : Int) (h1 : c <= r1) (h2 : c <= r2) :
    c <= rateMin r1 r2 := by
  dsimp [rateMin]
  split
  · exact h1
  · exact h2

theorem rateMin_comm (r1 r2 : Int) : rateMin r1 r2 = rateMin r2 r1 := by
  dsimp [rateMin]
  split <;> split
  · next h1 h2 => exact Int.le_antisymm h1 h2
  · rfl
  · rfl
  · next h1 h2 => exact False.elim (h2 (Int.le_of_lt (Int.lt_of_not_ge h1)))

theorem rateMin_nonneg (r1 r2 : Int) (h1 : 0 <= r1) (h2 : 0 <= r2) :
    0 <= rateMin r1 r2 :=
  rateMin_greatest 0 r1 r2 h1 h2

theorem linkFailProd_nonneg (q n : Int) (hq : 0 <= q) (hn : 0 <= n) :
    0 <= linkFailProd q n :=
  Int.mul_nonneg hq hn

theorem qnsat_timeout_bench_val : timeoutScale2 10 2 = 72 := rfl

theorem werner_fidelity_drop_cleared (wA wB den : Int) (hA : 0 <= wA) (hB : wB <= den) :
    wA * wB <= wA * den :=
  Int.mul_le_mul_of_nonneg_left hB hA

theorem multimode_fail_step_shrink (a q : Int) (ha : 0 <= a) (hq1 : q <= 1) :
    a * q <= a := by
  simpa [Int.mul_one] using Int.mul_le_mul_of_nonneg_left hq1 ha

theorem entanglement_decoherence_exponent_pos (t : Int) (ht : 0 <= t) :
    0 <= 2 * t :=
  Int.mul_nonneg (by decide : (0 : Int) <= 2) ht

end SatelliteQuantumQNSat
