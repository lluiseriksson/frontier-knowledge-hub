-- BrainOxygenTransportMRI.lean
-- Exact constructive Lean 4.36.0 (Init-only) theorems for arXiv:2612.10061

namespace BrainOxygenTransportMRI

def fickRate (f cA e : Int) : Int := f * cA * e

def capTransportCleared (lc pc pt : Int) : Int := lc * (pc - pt)

def tisTransport (lt pt : Int) : Int := lt * pt

def totalCondNum (lc lt : Int) : Int := lc * lt

def totalCondDen (lc lt : Int) : Int := lc + lt

theorem fickRate_nonneg (f cA e : Int) (hf : 0 <= f) (hc : 0 <= cA) (he : 0 <= e) :
    0 <= fickRate f cA e :=
  Int.mul_nonneg (Int.mul_nonneg hf hc) he

theorem fickRate_pos (f cA e : Int) (hf : 0 < f) (hc : 0 < cA) (he : 0 < e) :
    0 < fickRate f cA e :=
  Int.mul_pos (Int.mul_pos hf hc) he

theorem fickRate_zero_extraction (f cA : Int) : fickRate f cA 0 = 0 :=
  Int.mul_zero (f * cA)

theorem fickRate_monotone_oef (f cA e1 e2 : Int) (hf : 0 <= f) (hc : 0 <= cA) (he : e1 <= e2) :
    fickRate f cA e1 <= fickRate f cA e2 :=
  Int.mul_le_mul_of_nonneg_left he (Int.mul_nonneg hf hc)

theorem steady_state_pressure_balance (lc lt pc pt : Int)
    (hbal : lc * (pc - pt) = lt * pt) :
    (lc + lt) * pt = lc * pc := by
  rw [Int.add_mul, ← hbal, Int.mul_sub, Int.sub_eq_add_neg]
  have hc : lc * pt + (lc * pc + -(lc * pt)) = (lc * pt + -(lc * pt)) + lc * pc := by ac_rfl
  rw [hc, Int.add_right_neg, Int.zero_add]

theorem steady_state_cmro2_from_total (lc lt pc pt : Int)
    (hbal : (lc + lt) * pt = lc * pc) :
    (lc + lt) * (lt * pt) = lc * lt * pc := by
  have ha : (lc + lt) * (lt * pt) = lt * ((lc + lt) * pt) := by ac_rfl
  rw [ha, hbal]
  ac_rfl

theorem pressure_divider_nonneg (lc lt pc : Int) (hlc : 0 <= lc) (hsum : 0 < lc + lt) (hpc : 0 <= pc)
    (pt : Int) (hbal : (lc + lt) * pt = lc * pc) :
    0 <= pt := by
  have hprod : 0 <= (lc + lt) * pt := by
    rw [hbal]
    exact Int.mul_nonneg hlc hpc
  if hpt : 0 <= pt then
    exact hpt
  else
    have hlt : pt < 0 := Int.lt_of_not_ge hpt
    have hsub : 0 < 0 - pt := Int.sub_pos.mpr hlt
    rw [Int.zero_sub] at hsub
    have hneg : 0 < -((lc + lt) * pt) := by
      rw [← Int.mul_neg]
      exact Int.mul_pos hsum hsub
    have hs := Int.add_lt_add_left hneg ((lc + lt) * pt)
    rw [Int.add_right_neg, Int.add_zero] at hs
    exact absurd (Int.lt_of_le_of_lt hprod hs) (Int.lt_irrefl _)

theorem capillary_exceeds_tissue_oxygen (lc lt pc pt : Int)
    (hlc : 0 < lc) (hlt : 0 < lt) (hpc : 0 < pc)
    (hbal : (lc + lt) * pt = lc * pc) :
    pt < pc := by
  have hsum : 0 < lc + lt := Int.add_pos hlc hlt
  have hdiff : (lc + lt) * (pc - pt) = lt * pc := by
    rw [Int.mul_sub, Int.add_mul, hbal, Int.sub_eq_add_neg]
    have hc : lc * pc + lt * pc + -(lc * pc) = (lc * pc + -(lc * pc)) + lt * pc := by ac_rfl
    rw [hc, Int.add_right_neg, Int.zero_add]
  have hprod : 0 < (lc + lt) * (pc - pt) := by
    rw [hdiff]
    exact Int.mul_pos hlt hpc
  if hgt : 0 < pc - pt then
    exact Int.sub_pos.mp hgt
  else
    have hle : pc - pt <= 0 := Int.not_lt.mp hgt
    have hneg : 0 <= -(pc - pt) := by simpa [Int.zero_sub] using (Int.sub_nonneg.mpr hle)
    have hbad : 0 <= -((lc + lt) * (pc - pt)) := by
      rw [← Int.mul_neg]
      exact Int.mul_nonneg (Int.le_of_lt hsum) hneg
    have hs := Int.add_lt_add_of_lt_of_le hprod hbad
    rw [Int.add_right_neg, Int.zero_add] at hs
    exact absurd hs (Int.lt_irrefl 0)

theorem series_conductance_symm (lc lt : Int) :
    totalCondNum lc lt * totalCondDen lt lc = totalCondNum lt lc * totalCondDen lc lt := by
  dsimp [totalCondNum, totalCondDen]
  ac_rfl

theorem series_conductance_less_lc (lc lt : Int) (hlc : 0 < lc) :
    totalCondNum lc lt < lc * totalCondDen lc lt := by
  dsimp [totalCondNum, totalCondDen]
  rw [Int.mul_add]
  have hsq : 0 < lc * lc := Int.mul_pos hlc hlc
  have ha := Int.add_lt_add_right hsq (lc * lt)
  rwa [Int.zero_add] at ha

theorem series_conductance_less_lt (lc lt : Int) (hlt : 0 < lt) :
    totalCondNum lc lt < lt * totalCondDen lc lt := by
  dsimp [totalCondNum, totalCondDen]
  rw [Int.mul_add, Int.mul_comm lc lt]
  have hsq : 0 < lt * lt := Int.mul_pos hlt hlt
  have ha := Int.add_lt_add_left hsq (lt * lc)
  rwa [Int.add_zero] at ha

theorem harmonic_recip_cleared (lc lt : Int) :
    totalCondNum lc lt * (lt + lc) = totalCondDen lc lt * (lc * lt) := by
  dsimp [totalCondNum, totalCondDen]
  have h : lt + lc = lc + lt := Int.add_comm lt lc
  rw [h, Int.mul_comm]

theorem totalCondNum_pos (lc lt : Int) (hlc : 0 < lc) (hlt : 0 < lt) :
    0 < totalCondNum lc lt :=
  Int.mul_pos hlc hlt

theorem totalCondDen_pos (lc lt : Int) (hlc : 0 < lc) (hlt : 0 < lt) :
    0 < totalCondDen lc lt :=
  Int.add_pos hlc hlt

theorem cmro2_equal_conductance_half_pc (l pc : Int) :
    (l + l) * (l * pc) = l * (2 * l * pc) := by
  have h21 : (2 : Int) = 1 + 1 := rfl
  rw [h21, Int.add_mul 1 1 l, Int.one_mul, Int.add_mul l l pc, Int.mul_add]
  exact Int.add_mul l l (l * pc)

theorem tisTransport_monotone_pt (lt p1 p2 : Int) (hlt : 0 <= lt) (hp : p1 <= p2) :
    tisTransport lt p1 <= tisTransport lt p2 :=
  Int.mul_le_mul_of_nonneg_left hp hlt

theorem capTransport_monotone_pc (lc p1 p2 pt : Int) (hlc : 0 <= lc) (hp : p1 <= p2) :
    capTransportCleared lc p1 pt <= capTransportCleared lc p2 pt := by
  dsimp [capTransportCleared]
  exact Int.mul_le_mul_of_nonneg_left (Int.add_le_add_right hp (-pt)) hlc

theorem zero_capillary_pressure_zero_rate (lt : Int) :
    tisTransport lt 0 = 0 :=
  Int.mul_zero lt

theorem capillary_drop_cleared (lc pc cmro2 pt : Int)
    (heq : lc * pt = lc * pc - cmro2) :
    lc * (pc - pt) = cmro2 := by
  rw [Int.mul_sub, heq, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  have ha : lc * pc + (-(lc * pc) + cmro2) = (lc * pc + -(lc * pc)) + cmro2 := by ac_rfl
  rw [ha, Int.add_right_neg, Int.zero_add]

theorem extraction_zero_means_no_drop (lc pc pt : Int) (hlc : 0 < lc)
    (heq : capTransportCleared lc pc pt = 0) :
    pc = pt := by
  dsimp [capTransportCleared] at heq
  if hlt : pc < pt then
    exfalso
    have hsub : 0 < pt - pc := Int.sub_pos.mpr hlt
    have hm : 0 < lc * (pt - pc) := Int.mul_pos hlc hsub
    have hneg : lc * (pt - pc) = -(lc * (pc - pt)) := by
      rw [Int.mul_sub, Int.mul_sub, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg, Int.add_comm]
    rw [hneg, heq] at hm
    exact absurd hm (Int.lt_irrefl 0)
  else if hgt : pt < pc then
    exfalso
    have hm : 0 < lc * (pc - pt) := Int.mul_pos hlc (Int.sub_pos.mpr hgt)
    rw [heq] at hm
    exact absurd hm (Int.lt_irrefl 0)
  else
    exact Int.le_antisymm (Int.not_lt.mp hgt) (Int.not_lt.mp hlt)

end BrainOxygenTransportMRI
