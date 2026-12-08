/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11321
  Jia et al. — TriCal Joint Cost & Smooth Medoid Score Bounds
  (20 theorems, Init-only).
-/

namespace TricalStabilityRiskControl

def jointCost (m beta expSz : Int) : Int := m + beta * expSz

def smoothNum (m posSum : Int) : Int := m - posSum

def looGap (riskInfty riskLOO : Int) : Int := riskLOO - riskInfty

theorem jointCost_ge_m {m beta expSz : Int} (hb : 0 <= beta) (he : 0 <= expSz) :
    m <= jointCost m beta expSz := by
  unfold jointCost
  have h := Int.add_le_add_left (Int.mul_nonneg hb he) m
  rw [Int.add_zero] at h
  exact h

theorem jointCost_zero_beta (m expSz : Int) : jointCost m 0 expSz = m := by
  unfold jointCost
  rw [Int.zero_mul, Int.add_zero]

theorem jointCost_nonneg {m beta expSz : Int} (hm : 0 <= m) (hb : 0 <= beta) (he : 0 <= expSz) :
    0 <= jointCost m beta expSz :=
  Int.add_nonneg hm (Int.mul_nonneg hb he)

theorem jointCost_mono_m {m1 m2 beta expSz : Int} (hm : m1 <= m2) :
    jointCost m1 beta expSz <= jointCost m2 beta expSz :=
  Int.add_le_add_right hm _

theorem jointCost_mono_beta {m b1 b2 expSz : Int} (hb : b1 <= b2) (he : 0 <= expSz) :
    jointCost m b1 expSz <= jointCost m b2 expSz :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_right hb he) m

theorem jointCost_mono_sz {m beta s1 s2 : Int} (hb : 0 <= beta) (hs : s1 <= s2) :
    jointCost m beta s1 <= jointCost m beta s2 :=
  Int.add_le_add_left (Int.mul_le_mul_of_nonneg_left hs hb) m

theorem smoothNum_nonneg {m posSum : Int} (h : posSum <= m) : 0 <= smoothNum m posSum :=
  Int.sub_nonneg_of_le h

theorem smoothNum_le_m {m posSum : Int} (h : 0 <= posSum) : smoothNum m posSum <= m :=
  Int.sub_le_self m h

theorem smoothNum_exact_sim (m : Int) : smoothNum m m = 0 := Int.sub_self m

theorem smoothNum_zero_sim (m : Int) : smoothNum m 0 = m := Int.sub_zero m

theorem smoothNum_anti_posSum {m p1 p2 : Int} (hp : p1 <= p2) :
    smoothNum m p2 <= smoothNum m p1 := Int.sub_le_sub_left hp m

theorem smoothNum_mono_m {m1 m2 posSum : Int} (hm : m1 <= m2) :
    smoothNum m1 posSum <= smoothNum m2 posSum := Int.sub_le_sub_right hm posSum

theorem looGap_nonneg {rInf rLoo : Int} (h : rInf <= rLoo) : 0 <= looGap rInf rLoo :=
  Int.sub_nonneg_of_le h

theorem looGap_stable (r : Int) : looGap r r = 0 := Int.sub_self r

theorem looGap_shift (rInf rLoo c : Int) :
    looGap (rInf + c) (rLoo + c) = looGap rInf rLoo :=
  Int.add_sub_add_right rLoo c rInf

theorem jointCost_add_m (d m beta expSz : Int) :
    jointCost (m + d) beta expSz = d + jointCost m beta expSz := by
  unfold jointCost
  rw [Int.add_comm m d, Int.add_assoc d m (beta * expSz)]

theorem jointCost_sample : jointCost 12 2 5 = 22 := rfl

theorem smoothNum_sample : smoothNum 10 6 = 4 := rfl

theorem looGap_sample : looGap 3 5 = 2 := rfl

theorem jointCost_zero_sample : jointCost 8 0 11 = 8 := rfl

end TricalStabilityRiskControl
