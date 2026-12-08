/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11647
  Han, Wu, Wierman & Ren — Data Center Water Consumption Across Subwatersheds
  (20 theorems, Init-only).
-/

namespace DatacenterWaterShareBounds

def dcNum (wOn eDc pDc : Nat) : Nat := wOn + eDc * pDc

def basinDen (cIrr cPs eUs gUs : Nat) : Nat := cIrr + cPs + eUs * gUs

theorem dcNum_zero_all : dcNum 0 0 0 = 0 := rfl

theorem dcNum_ge_direct (wOn eDc pDc : Nat) : wOn <= dcNum wOn eDc pDc :=
  Nat.le_add_right wOn (eDc * pDc)

theorem dcNum_ge_indirect (wOn eDc pDc : Nat) : eDc * pDc <= dcNum wOn eDc pDc :=
  Nat.le_add_left (eDc * pDc) wOn

theorem dcNum_zero_grid (wOn eDc : Nat) : dcNum wOn eDc 0 = wOn := by
  unfold dcNum
  rw [Nat.mul_zero, Nat.add_zero]

theorem dcNum_zero_wue (wOn pDc : Nat) : dcNum wOn 0 pDc = wOn := by
  unfold dcNum
  rw [Nat.zero_mul, Nat.add_zero]

theorem dcNum_mono_direct {w1 w2 eDc pDc : Nat} (h : w1 <= w2) :
    dcNum w1 eDc pDc <= dcNum w2 eDc pDc :=
  Nat.add_le_add_right h (eDc * pDc)

theorem dcNum_mono_power {wOn eDc p1 p2 : Nat} (h : p1 <= p2) :
    dcNum wOn eDc p1 <= dcNum wOn eDc p2 :=
  Nat.add_le_add_left (Nat.mul_le_mul_left eDc h) wOn

theorem dcNum_mono_wue {wOn e1 e2 pDc : Nat} (h : e1 <= e2) :
    dcNum wOn e1 pDc <= dcNum wOn e2 pDc :=
  Nat.add_le_add_left (Nat.mul_le_mul_right pDc h) wOn

theorem basinDen_ge_irr (cIrr cPs eUs gUs : Nat) :
    cIrr <= basinDen cIrr cPs eUs gUs := by
  unfold basinDen
  exact Nat.le_trans (Nat.le_add_right cIrr cPs) (Nat.le_add_right (cIrr + cPs) (eUs * gUs))

theorem basinDen_ge_ps (cIrr cPs eUs gUs : Nat) :
    cPs <= basinDen cIrr cPs eUs gUs := by
  unfold basinDen
  exact Nat.le_trans (Nat.le_add_left cPs cIrr) (Nat.le_add_right (cIrr + cPs) (eUs * gUs))

theorem basinDen_ge_hydro (cIrr cPs eUs gUs : Nat) :
    eUs * gUs <= basinDen cIrr cPs eUs gUs :=
  Nat.le_add_left (eUs * gUs) (cIrr + cPs)

theorem basinDen_mono_irr {i1 i2 p e g : Nat} (h : i1 <= i2) :
    basinDen i1 p e g <= basinDen i2 p e g :=
  Nat.add_le_add_right (Nat.add_le_add_right h p) (e * g)

theorem basinDen_mono_hydro {i p e g1 g2 : Nat} (h : g1 <= g2) :
    basinDen i p e g1 <= basinDen i p e g2 :=
  Nat.add_le_add_left (Nat.mul_le_mul_left e h) (i + p)

theorem basinDen_pos_of_irr {i p e g : Nat} (hi : 0 < i) :
    0 < basinDen i p e g :=
  Nat.lt_of_lt_of_le hi (basinDen_ge_irr i p e g)

theorem share_cross_mono {n d1 d2 : Nat} (h : d1 <= d2) :
    n * d1 <= n * d2 :=
  Nat.mul_le_mul_left n h

theorem share_unit_cap {wOn eDc pDc cIrr cPs eUs gUs : Nat}
    (h : dcNum wOn eDc pDc <= basinDen cIrr cPs eUs gUs) :
    dcNum wOn eDc pDc <= basinDen cIrr cPs eUs gUs := h

theorem dcNum_lbnl_match (wOn wOff : Nat) : dcNum wOn 1 wOff = wOn + wOff := by
  unfold dcNum
  rw [Nat.one_mul]

theorem dcNum_sample : dcNum 20 2 40 = 100 := rfl

theorem basinDen_sample : basinDen 500 300 3 100 = 1100 := rfl

theorem share_sample_le : dcNum 20 2 40 <= basinDen 500 300 3 100 := by decide

end DatacenterWaterShareBounds
