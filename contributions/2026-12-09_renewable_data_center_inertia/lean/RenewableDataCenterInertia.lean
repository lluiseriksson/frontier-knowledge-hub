/-
  RenewableDataCenterInertia (arXiv:2612.10376)
  Zero-dependency Init-only exact integer formalization of renewable
  penetration, conventional inertia scaling H(p), battery bridging
  energy-time identities, and wind cubic scaling.
-/

namespace RenewableDataCenterInertia

def inertiaNum (hMin hFull pConv pTot : Int) : Int :=
  hMin * pTot + (hFull - hMin) * pConv

theorem inertia_at_zero_re (hMin hFull pTot : Int) :
    inertiaNum hMin hFull pTot pTot = hFull * pTot := by
  dsimp [inertiaNum]
  rw [← Int.add_mul]
  have h1 : hMin + (hFull - hMin) = hFull := by
    rw [Int.sub_eq_add_neg, Int.add_left_comm, Int.add_right_neg, Int.add_zero]
  rw [h1]

theorem inertia_at_full_re (hMin hFull pTot : Int) :
    inertiaNum hMin hFull 0 pTot = hMin * pTot := by
  dsimp [inertiaNum]
  rw [Int.mul_zero, Int.add_zero]

theorem inertia_ge_min (hMin hFull pConv pTot : Int)
    (hh : hMin <= hFull) (hpc : 0 <= pConv) :
    hMin * pTot <= inertiaNum hMin hFull pConv pTot := by
  dsimp [inertiaNum]
  have hd : 0 <= hFull - hMin := Int.sub_nonneg.mpr hh
  have hp : 0 <= (hFull - hMin) * pConv := Int.mul_nonneg hd hpc
  have hsum : hMin * pTot + 0 <= hMin * pTot + (hFull - hMin) * pConv :=
    Int.add_le_add_left hp _
  rw [Int.add_zero] at hsum
  exact hsum

theorem inertia_le_full (hMin hFull pConv pTot : Int)
    (hh : hMin <= hFull) (hle : pConv <= pTot) :
    inertiaNum hMin hFull pConv pTot <= hFull * pTot := by
  dsimp [inertiaNum]
  have hd : 0 <= hFull - hMin := Int.sub_nonneg.mpr hh
  have hmul : (hFull - hMin) * pConv <= (hFull - hMin) * pTot :=
    Int.mul_le_mul_of_nonneg_left hle hd
  have hsum : hMin * pTot + (hFull - hMin) * pConv <= hMin * pTot + (hFull - hMin) * pTot :=
    Int.add_le_add_left hmul _
  have hr : hMin * pTot + (hFull - hMin) * pTot = hFull * pTot := by
    have hi : inertiaNum hMin hFull pTot pTot = hFull * pTot :=
      inertia_at_zero_re hMin hFull pTot
    exact hi
  rw [hr] at hsum
  exact hsum

theorem inertia_monotone_in_conv (hMin hFull pConv1 pConv2 pTot : Int)
    (hh : hMin <= hFull) (hle : pConv1 <= pConv2) :
    inertiaNum hMin hFull pConv1 pTot <= inertiaNum hMin hFull pConv2 pTot := by
  dsimp [inertiaNum]
  have hd : 0 <= hFull - hMin := Int.sub_nonneg.mpr hh
  have hmul : (hFull - hMin) * pConv1 <= (hFull - hMin) * pConv2 :=
    Int.mul_le_mul_of_nonneg_left hle hd
  exact Int.add_le_add_left hmul _

theorem penetration_sum_total (pRe pTot : Int) :
    pRe + (pTot - pRe) = pTot := by
  rw [Int.sub_eq_add_neg, Int.add_left_comm, Int.add_right_neg, Int.add_zero]

theorem conv_share_nonneg (pRe pTot : Int) (hle : pRe <= pTot) :
    0 <= pTot - pRe :=
  Int.sub_nonneg.mpr hle

theorem conv_share_antitone (pRe1 pRe2 pTot : Int) (hle : pRe1 <= pRe2) :
    pTot - pRe2 <= pTot - pRe1 :=
  Int.sub_le_sub_left hle pTot

theorem battery_bridge_example :
    100 * 3600 = 20000 * 18 := by
  decide

theorem battery_bridge_ratio :
    100 * 200 = 20000 * 1 := by
  decide

theorem bridge_time_monotone_energy (e1 e2 pLoad : Int)
    (he : e1 <= e2) (hp : 0 <= pLoad) :
    e1 * pLoad <= e2 * pLoad :=
  Int.mul_le_mul_of_nonneg_right he hp

theorem wind_cubic_double (c v : Int) :
    c * ((2 * v) * (2 * v) * (2 * v)) = 8 * (c * (v * v * v)) := by
  have h1 : (2 * v) * (2 * v) * (2 * v) = 8 * (v * v * v) := by
    have h4 : (2 : Int) * 2 = 4 := by decide
    have h8 : (4 : Int) * 2 = 8 := by decide
    have hs : (2 * v) * (2 * v) = 4 * (v * v) := by
      rw [Int.mul_assoc 2 v (2 * v), Int.mul_left_comm v 2 v, ← Int.mul_assoc 2 2 (v * v), h4]
    rw [hs, Int.mul_assoc 4 (v * v) (2 * v), Int.mul_left_comm (v * v) 2 v,
        ← Int.mul_assoc 4 2 ((v * v) * v), h8]
  rw [h1, Int.mul_left_comm]

theorem wind_cubic_nonneg (c v : Int) (hc : 0 <= c) (hv : 0 <= v) :
    0 <= c * (v * v * v) :=
  Int.mul_nonneg hc (Int.mul_nonneg (Int.mul_nonneg hv hv) hv)

theorem wind_cubic_monotone (c v1 v2 : Int)
    (hc : 0 <= c) (hv1 : 0 <= v1) (hle : v1 <= v2) :
    c * (v1 * v1 * v1) <= c * (v2 * v2 * v2) := by
  have hv2 : 0 <= v2 := Int.le_trans hv1 hle
  have hsq : v1 * v1 <= v2 * v2 := Int.mul_le_mul hle hle hv1 hv2
  have hv2sq : 0 <= v2 * v2 := Int.mul_nonneg hv2 hv2
  have hcb : v1 * v1 * v1 <= v2 * v2 * v2 := Int.mul_le_mul hsq hle hv1 hv2sq
  exact Int.mul_le_mul_of_nonneg_left hcb hc

theorem solar_power_nonneg (pRated irr : Int) (hp : 0 <= pRated) (hg : 0 <= irr) :
    0 <= pRated * irr :=
  Int.mul_nonneg hp hg

theorem solar_power_monotone (pRated irr1 irr2 : Int) (hp : 0 <= pRated) (hle : irr1 <= irr2) :
    pRated * irr1 <= pRated * irr2 :=
  Int.mul_le_mul_of_nonneg_left hle hp

theorem net_load_nonneg (pLoad pRe : Int) (hle : pRe <= pLoad) :
    0 <= pLoad - pRe :=
  Int.sub_nonneg.mpr hle

theorem net_load_le_load (pLoad pRe : Int) (hre : 0 <= pRe) :
    pLoad - pRe <= pLoad := by
  have hs : pLoad - pRe <= pLoad - 0 := Int.sub_le_sub_left hre pLoad
  rw [Int.sub_zero] at hs
  exact hs

theorem thermal_safety_margin (tCrit tCase : Int) (hle : tCase <= tCrit) :
    0 <= tCrit - tCase :=
  Int.sub_nonneg.mpr hle

theorem inertia_gap_split (hMin hFull pTot : Int) :
    inertiaNum hMin hFull 0 pTot + (hFull - hMin) * pTot =
      inertiaNum hMin hFull pTot pTot := by
  rw [inertia_at_full_re, inertia_at_zero_re, ← Int.add_mul]
  have h1 : hMin + (hFull - hMin) = hFull := by
    rw [Int.sub_eq_add_neg, Int.add_left_comm, Int.add_right_neg, Int.add_zero]
  rw [h1]

end RenewableDataCenterInertia
