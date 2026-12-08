/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11334
  Currell & Webb — Water Radiolysis Stoichiometry & Surface H-Atom Conservation
  (20 theorems, Init-only).
-/

namespace RadiolysisStoichiometryBalance

def metalHydYield (scale f : Int) : Int := f + (scale - f)

def radDoseNum (rhoM dDot gi : Int) : Int := rhoM * dDot * gi

def atomDelta (prodH reactH : Int) : Int := prodH - reactH

theorem metalHydYield_conserved (scale f : Int) : metalHydYield scale f = scale := by
  unfold metalHydYield
  rw [@Int.sub_eq_add_neg scale f, Int.add_comm scale (-f), <- Int.add_assoc f (-f) scale]
  rw [Int.add_right_neg, Int.zero_add]

theorem metalHydYield_zero_f (scale : Int) : metalHydYield scale 0 = scale :=
  metalHydYield_conserved scale 0

theorem metalHydYield_full_f (scale : Int) : metalHydYield scale scale = scale :=
  metalHydYield_conserved scale scale

theorem h2Yield_nonneg {scale f : Int} (h : f <= scale) : 0 <= scale - f :=
  Int.sub_nonneg_of_le h

theorem h2Yield_anti {scale f1 f2 : Int} (h : f1 <= f2) : scale - f2 <= scale - f1 :=
  Int.sub_le_sub_left h scale

theorem radDoseNum_nonneg {rhoM dDot gi : Int}
    (hr : 0 <= rhoM) (hd : 0 <= dDot) (hg : 0 <= gi) :
    0 <= radDoseNum rhoM dDot gi :=
  Int.mul_nonneg (Int.mul_nonneg hr hd) hg

theorem radDoseNum_zero_dose (rhoM gi : Int) : radDoseNum rhoM 0 gi = 0 := by
  unfold radDoseNum
  rw [Int.mul_zero, Int.zero_mul]

theorem radDoseNum_zero_g (rhoM dDot : Int) : radDoseNum rhoM dDot 0 = 0 :=
  Int.mul_zero (rhoM * dDot)

theorem radDoseNum_mono_dose {rhoM d1 d2 gi : Int}
    (hr : 0 <= rhoM) (hd : d1 <= d2) (hg : 0 <= gi) :
    radDoseNum rhoM d1 gi <= radDoseNum rhoM d2 gi :=
  Int.mul_le_mul_of_nonneg_right (Int.mul_le_mul_of_nonneg_left hd hr) hg

theorem radDoseNum_mono_g {rhoM dDot g1 g2 : Int}
    (hr : 0 <= rhoM) (hd : 0 <= dDot) (hg : g1 <= g2) :
    radDoseNum rhoM dDot g1 <= radDoseNum rhoM dDot g2 :=
  Int.mul_le_mul_of_nonneg_left hg (Int.mul_nonneg hr hd)

theorem radDoseNum_add_g (rhoM dDot g1 g2 : Int) :
    radDoseNum rhoM dDot (g1 + g2) = radDoseNum rhoM dDot g1 + radDoseNum rhoM dDot g2 :=
  Int.mul_add (rhoM * dDot) g1 g2

theorem atomDelta_balanced {p r : Int} (h : p = r) : atomDelta p r = 0 := by
  unfold atomDelta
  rw [h, Int.sub_self]

theorem atomDelta_oh_peroxide_h : atomDelta 2 (2 * 1) = 0 := rfl

theorem atomDelta_oh_peroxide_o : atomDelta 2 (2 * 1) = 0 := rfl

theorem atomDelta_recomb_water_h : atomDelta 2 (1 + 1) = 0 := rfl

theorem atomDelta_recomb_water_o : atomDelta 1 (0 + 1) = 0 := rfl

theorem atomDelta_h2_h : atomDelta 2 (2 * 1) = 0 := rfl

theorem metalHydYield_sample : metalHydYield 10 3 = 10 := rfl

theorem radDoseNum_sample : radDoseNum 2 5 3 = 30 := rfl

theorem h2Yield_sample : (10 : Int) - 4 = 6 := rfl

end RadiolysisStoichiometryBalance
