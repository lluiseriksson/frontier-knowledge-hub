/-
  arXiv:2612.10932 — Radiobiological Compartment Conservation, Michaelis-Menten & Logistic Growth
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace RadiobioCompartmentConservation

def nInactive (nTot nP nH : Int) : Int := nTot - nP - nH

def mmNum (gMax gRel u : Int) : Int := gMax * gRel * u

def mmDen (u k : Int) : Int := u + k

def mmCapScaled (gMax gRel u k : Int) : Int := (gMax * gRel) * (u + k)

def logGrowthNum (mu q qMax : Int) : Int := mu * (qMax - q) * q

theorem compartment_sum (nTot nP nH : Int) :
    nP + nH + nInactive nTot nP nH = nTot := by
  unfold nInactive
  rw [@Int.sub_eq_add_neg (nTot - nP) nH, @Int.sub_eq_add_neg nTot nP]
  rw [Int.add_assoc nP nH (nTot + -nP + -nH), Int.add_comm nH (nTot + -nP + -nH)]
  rw [Int.add_assoc (nTot + -nP) (-nH) nH, Int.add_left_neg, Int.add_zero]
  rw [Int.add_comm nP (nTot + -nP), Int.add_assoc nTot (-nP) nP, Int.add_left_neg, Int.add_zero]

theorem nInactive_nonneg {nTot nP nH : Int} (h : nP + nH <= nTot) :
    0 <= nInactive nTot nP nH := by
  unfold nInactive
  rw [Int.sub_sub]
  exact Int.sub_nonneg_of_le h

theorem nInactive_zero_full (nP nH : Int) : nInactive (nP + nH) nP nH = 0 := by
  unfold nInactive
  rw [Int.sub_sub, Int.sub_self]

theorem nInactive_zero_active (nTot : Int) : nInactive nTot 0 0 = nTot := by
  unfold nInactive
  rw [Int.sub_zero, Int.sub_zero]

theorem nInactive_mono_nTot {t1 t2 nP nH : Int} (h : t1 <= t2) :
    nInactive t1 nP nH <= nInactive t2 nP nH := by
  unfold nInactive
  exact Int.sub_le_sub_right (Int.sub_le_sub_right h nP) nH

theorem nInactive_anti_nP {nTot p1 p2 nH : Int} (h : p1 <= p2) :
    nInactive nTot p2 nH <= nInactive nTot p1 nH := by
  unfold nInactive
  rw [@Int.sub_eq_add_neg nTot p2, @Int.sub_eq_add_neg nTot p1]
  exact Int.sub_le_sub_right (Int.add_le_add_left (Int.neg_le_neg h) nTot) nH

theorem nInactive_anti_nH {nTot nP h1 h2 : Int} (h : h1 <= h2) :
    nInactive nTot nP h2 <= nInactive nTot nP h1 := by
  unfold nInactive
  rw [@Int.sub_eq_add_neg (nTot - nP) h2, @Int.sub_eq_add_neg (nTot - nP) h1]
  exact Int.add_le_add_left (Int.neg_le_neg h) (nTot - nP)

theorem mmNum_nonneg {gMax gRel u : Int} (hg : 0 <= gMax) (hr : 0 <= gRel) (hu : 0 <= u) :
    0 <= mmNum gMax gRel u :=
  Int.mul_nonneg (Int.mul_nonneg hg hr) hu

theorem mmNum_zero_u (gMax gRel : Int) : mmNum gMax gRel 0 = 0 := by
  unfold mmNum
  rw [Int.mul_zero]

theorem mmDen_pos {u k : Int} (hu : 0 <= u) (hk : 0 < k) : 0 < mmDen u k := by
  unfold mmDen
  have h := Int.add_le_add_right hu k
  rw [Int.zero_add] at h
  exact Int.lt_of_lt_of_le hk h

theorem mmCap_gap (gMax gRel u k : Int) :
    mmCapScaled gMax gRel u k - mmNum gMax gRel u = gMax * gRel * k := by
  unfold mmCapScaled mmNum
  rw [Int.mul_add (gMax * gRel) u k, Int.add_comm (gMax * gRel * u) (gMax * gRel * k)]
  rw [Int.add_sub_cancel]

theorem mmNum_le_cap {gMax gRel u k : Int} (hgr : 0 <= gMax * gRel) (hk : 0 <= k) :
    mmNum gMax gRel u <= mmCapScaled gMax gRel u k := by
  apply Int.le_of_sub_nonneg
  rw [mmCap_gap]
  exact Int.mul_nonneg hgr hk

theorem mmNum_lt_cap {gMax gRel u k : Int} (hgr : 0 < gMax * gRel) (hk : 0 < k) :
    mmNum gMax gRel u < mmCapScaled gMax gRel u k := by
  apply Int.sub_pos.mp
  rw [mmCap_gap]
  exact Int.mul_pos hgr hk

theorem mmNum_mono_u {gMax gRel u1 u2 : Int} (hgr : 0 <= gMax * gRel) (hu : u1 <= u2) :
    mmNum gMax gRel u1 <= mmNum gMax gRel u2 :=
  Int.mul_le_mul_of_nonneg_left hu hgr

theorem logGrowth_nonneg {mu q qMax : Int} (hmu : 0 <= mu) (hq0 : 0 <= q) (hqm : q <= qMax) :
    0 <= logGrowthNum mu q qMax :=
  Int.mul_nonneg (Int.mul_nonneg hmu (Int.sub_nonneg_of_le hqm)) hq0

theorem logGrowth_zero_q (mu qMax : Int) : logGrowthNum mu 0 qMax = 0 := by
  unfold logGrowthNum
  rw [Int.mul_zero]

theorem logGrowth_at_cap (mu qMax : Int) : logGrowthNum mu qMax qMax = 0 := by
  unfold logGrowthNum
  rw [Int.sub_self, Int.mul_zero, Int.zero_mul]

theorem logGrowth_symm (mu q qMax : Int) :
    logGrowthNum mu (qMax - q) qMax = logGrowthNum mu q qMax := by
  unfold logGrowthNum
  have hs : qMax - (qMax - q) = q := by
    rw [@Int.sub_eq_add_neg qMax (qMax - q), @Int.sub_eq_add_neg qMax q, @Int.neg_add qMax (-q), Int.neg_neg]
    rw [<- Int.add_assoc qMax (-qMax) q, Int.add_right_neg, Int.zero_add]
  rw [hs, Int.mul_assoc mu q (qMax - q), Int.mul_comm q (qMax - q), <- Int.mul_assoc mu (qMax - q) q]

theorem logGrowth_zero_mu (q qMax : Int) : logGrowthNum 0 q qMax = 0 := by
  unfold logGrowthNum
  rw [Int.zero_mul, Int.zero_mul]

theorem logGrowth_mono_mu {m1 m2 q qMax : Int} (hq0 : 0 <= q) (hqm : q <= qMax) (hm : m1 <= m2) :
    logGrowthNum m1 q qMax <= logGrowthNum m2 q qMax := by
  unfold logGrowthNum
  have h1 := Int.mul_le_mul_of_nonneg_right hm (Int.sub_nonneg_of_le hqm)
  exact Int.mul_le_mul_of_nonneg_right h1 hq0

end RadiobioCompartmentConservation
