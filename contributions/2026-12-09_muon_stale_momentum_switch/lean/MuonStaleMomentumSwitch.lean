/-
  arXiv:2612.10927 — Muon Stale Momentum & Data-Switch Forgetting Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace MuonStaleMomentumSwitch

def oddPolyScaled (a1 a3 a5 z : Int) : Int :=
  z * (a1 + z * z * (a3 + z * z * a5))

def i50Delta (lStart lEnd : Int) : Int := lEnd - lStart

def switchExcess (lM lAw : Int) : Int := lM - lAw

def paretoGain (laRet laInt lbRet lbInt : Int) : Int :=
  (laRet - laInt) - (lbInt - lbRet)

def staleStep (betaH hPrev : Int) : Int := betaH * hPrev

theorem oddPolyScaled_zero (a1 a3 a5 : Int) : oddPolyScaled a1 a3 a5 0 = 0 := by
  unfold oddPolyScaled
  rw [Int.zero_mul]

theorem oddPolyScaled_neg (a1 a3 a5 z : Int) :
    oddPolyScaled a1 a3 a5 (-z) = -oddPolyScaled a1 a3 a5 z := by
  unfold oddPolyScaled
  rw [Int.neg_mul_neg, Int.neg_mul]

theorem oddPolyScaled_pair_cancel (a1 a3 a5 z : Int) :
    oddPolyScaled a1 a3 a5 z + oddPolyScaled a1 a3 a5 (-z) = 0 := by
  rw [oddPolyScaled_neg]
  exact Int.add_right_neg (oddPolyScaled a1 a3 a5 z)

theorem oddPolyScaled_at_one (a1 a3 a5 : Int) :
    oddPolyScaled a1 a3 a5 1 = a1 + (a3 + a5) := by
  unfold oddPolyScaled
  rw [Int.one_mul, Int.one_mul, Int.one_mul, Int.one_mul]

theorem oddPolyScaled_scale_coeffs (k a1 a3 a5 z : Int) :
    oddPolyScaled (k * a1) (k * a3) (k * a5) z = k * oddPolyScaled a1 a3 a5 z := by
  unfold oddPolyScaled
  rw [<- Int.mul_assoc (z * z) k a5, Int.mul_comm (z * z) k, Int.mul_assoc k (z * z) a5]
  rw [<- Int.mul_add k a3 (z * z * a5), <- Int.mul_assoc (z * z) k (a3 + z * z * a5)]
  rw [Int.mul_comm (z * z) k, Int.mul_assoc k (z * z) (a3 + z * z * a5)]
  rw [<- Int.mul_add k a1 (z * z * (a3 + z * z * a5))]
  rw [<- Int.mul_assoc z k (a1 + z * z * (a3 + z * z * a5)), Int.mul_comm z k]
  rw [Int.mul_assoc k z (a1 + z * z * (a3 + z * z * a5))]

theorem i50_excess_cancels_base (lStart lM lAw : Int) :
    i50Delta lStart lM - i50Delta lStart lAw = switchExcess lM lAw := by
  unfold i50Delta switchExcess
  rw [@Int.sub_eq_add_neg lM lStart, @Int.sub_eq_add_neg lAw lStart]
  rw [@Int.sub_eq_add_neg (lM + -lStart) (lAw + -lStart), @Int.neg_add lAw (-lStart), Int.neg_neg]
  rw [Int.add_assoc lM (-lStart) (-lAw + lStart), Int.add_comm (-lStart) (-lAw + lStart)]
  rw [Int.add_assoc (-lAw) lStart (-lStart), Int.add_right_neg, Int.add_zero]
  rw [<- @Int.sub_eq_add_neg lM lAw]

theorem i50Delta_shift (lStart lEnd c : Int) :
    i50Delta (lStart + c) (lEnd + c) = i50Delta lStart lEnd := by
  unfold i50Delta
  rw [@Int.sub_eq_add_neg (lEnd + c) (lStart + c), @Int.neg_add lStart c]
  rw [Int.add_assoc lEnd c (-lStart + -c), Int.add_comm c (-lStart + -c)]
  rw [Int.add_assoc (-lStart) (-c) c, Int.add_left_neg, Int.add_zero]
  rw [<- @Int.sub_eq_add_neg lEnd lStart]

theorem i50Delta_nonneg {lStart lEnd : Int} (h : lStart <= lEnd) : 0 <= i50Delta lStart lEnd :=
  Int.sub_nonneg_of_le h

theorem i50Delta_zero (l : Int) : i50Delta l l = 0 := Int.sub_self l

theorem switchExcess_anti (lM lAw : Int) : switchExcess lAw lM = -switchExcess lM lAw := by
  unfold switchExcess
  rw [@Int.sub_eq_add_neg lAw lM, @Int.sub_eq_add_neg lM lAw, @Int.neg_add lM (-lAw), Int.neg_neg]
  rw [Int.add_comm (-lM) lAw]

theorem paretoGain_sum_form (laRet laInt lbRet lbInt : Int) :
    paretoGain laRet laInt lbRet lbInt = (laRet + lbRet) - (laInt + lbInt) := by
  unfold paretoGain
  rw [@Int.sub_eq_add_neg laRet laInt, @Int.sub_eq_add_neg lbInt lbRet]
  rw [@Int.sub_eq_add_neg (laRet + -laInt) (lbInt + -lbRet), @Int.neg_add lbInt (-lbRet), Int.neg_neg]
  rw [Int.add_assoc laRet (-laInt) (-lbInt + lbRet), Int.add_comm (-laInt) (-lbInt + lbRet)]
  rw [Int.add_assoc (-lbInt) lbRet (-laInt), Int.add_comm (-lbInt) (lbRet + -laInt)]
  rw [Int.add_assoc lbRet (-laInt) (-lbInt), <- Int.add_assoc laRet lbRet (-laInt + -lbInt)]
  rw [<- @Int.neg_add laInt lbInt, <- @Int.sub_eq_add_neg (laRet + lbRet) (laInt + lbInt)]

theorem paretoGain_nonneg {laRet laInt lbRet lbInt : Int}
    (h : lbInt - lbRet <= laRet - laInt) : 0 <= paretoGain laRet laInt lbRet lbInt :=
  Int.sub_nonneg_of_le h

theorem paretoGain_zero_interv (la lb : Int) : paretoGain la la lb lb = 0 := by
  unfold paretoGain
  rw [Int.sub_self, Int.sub_self, Int.sub_zero]

theorem paretoGain_mono_benefit {la1 la2 laInt lbRet lbInt : Int} (h : la1 <= la2) :
    paretoGain la1 laInt lbRet lbInt <= paretoGain la2 laInt lbRet lbInt := by
  unfold paretoGain
  exact Int.sub_le_sub_right (Int.sub_le_sub_right h laInt) (lbInt - lbRet)

theorem paretoGain_anti_cost {laRet laInt lbRet b1 b2 : Int} (h : b1 <= b2) :
    paretoGain laRet laInt lbRet b2 <= paretoGain laRet laInt lbRet b1 := by
  unfold paretoGain
  rw [@Int.sub_eq_add_neg (laRet - laInt) (b2 - lbRet), @Int.sub_eq_add_neg (laRet - laInt) (b1 - lbRet)]
  exact Int.add_le_add_left (Int.neg_le_neg (Int.sub_le_sub_right h lbRet)) (laRet - laInt)

theorem staleStep_nonneg {betaH hPrev : Int} (hb : 0 <= betaH) (hh : 0 <= hPrev) :
    0 <= staleStep betaH hPrev :=
  Int.mul_nonneg hb hh

theorem staleStep_zero_beta (hPrev : Int) : staleStep 0 hPrev = 0 := by
  unfold staleStep
  rw [Int.zero_mul]

theorem staleStep_zero_m (betaH : Int) : staleStep betaH 0 = 0 := by
  unfold staleStep
  rw [Int.mul_zero]

theorem staleStep_mono_prev {betaH h1 h2 : Int} (hb : 0 <= betaH) (hh : h1 <= h2) :
    staleStep betaH h1 <= staleStep betaH h2 :=
  Int.mul_le_mul_of_nonneg_left hh hb

theorem staleStep_contraction {betaH scale hPrev : Int}
    (hh : 0 <= hPrev) (hb : betaH <= scale) :
    staleStep betaH hPrev <= scale * hPrev := by
  unfold staleStep
  exact Int.mul_le_mul_of_nonneg_right hb hh

end MuonStaleMomentumSwitch
