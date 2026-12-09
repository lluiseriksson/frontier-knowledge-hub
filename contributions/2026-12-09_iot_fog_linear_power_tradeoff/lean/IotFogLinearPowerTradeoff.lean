/-
  arXiv:2612.10771 — IoT-Fog-Cloud Linear Power Envelope & Total Power Additivity Laws
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace IotFogLinearPowerTradeoff

def powerNum (pIdle pMax w c : Int) : Int := pIdle * c + w * (pMax - pIdle)
def tpcSum (rnp tnp enp osnp : Int) : Int := rnp + tnp + enp + osnp

theorem power_at_zero (pIdle pMax c : Int) :
    powerNum pIdle pMax 0 c = pIdle * c := by
  unfold powerNum
  rw [Int.zero_mul, Int.add_zero]

theorem power_at_cap (pIdle pMax c : Int) :
    powerNum pIdle pMax c c = pMax * c := by
  unfold powerNum
  rw [Int.mul_sub, Int.mul_comm c pMax, Int.mul_comm c pIdle]
  rw [← Int.add_sub_assoc, Int.add_comm (pIdle * c) (pMax * c), Int.add_sub_cancel]

theorem power_diff (pIdle pMax w1 w2 c : Int) :
    powerNum pIdle pMax w2 c - powerNum pIdle pMax w1 c =
      (w2 - w1) * (pMax - pIdle) := by
  unfold powerNum
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc (pIdle * c) (w2 * (pMax - pIdle))]
  rw [Int.add_comm (w2 * (pMax - pIdle)) (-(pIdle * c) + -(w1 * (pMax - pIdle)))]
  rw [← Int.add_assoc (pIdle * c) (-(pIdle * c) + -(w1 * (pMax - pIdle))) (w2 * (pMax - pIdle))]
  rw [← Int.add_assoc (pIdle * c) (-(pIdle * c)) (-(w1 * (pMax - pIdle)))]
  rw [Int.add_right_neg, Int.zero_add, Int.add_comm (-(w1 * (pMax - pIdle))) (w2 * (pMax - pIdle))]
  rw [← Int.sub_eq_add_neg, ← Int.sub_mul]

theorem power_ge_idle {pIdle pMax w c : Int} (hpm : pIdle <= pMax) (hw : 0 <= w) :
    pIdle * c <= powerNum pIdle pMax w c := by
  unfold powerNum
  exact Int.le_add_of_nonneg_right (Int.mul_nonneg hw (Int.sub_nonneg.mpr hpm))

theorem power_le_max {pIdle pMax w c : Int} (hpm : pIdle <= pMax) (hwc : w <= c) :
    powerNum pIdle pMax w c <= pMax * c := by
  have hd : 0 <= pMax * c - powerNum pIdle pMax w c := by
    rw [← power_at_cap pIdle pMax c, power_diff]
    exact Int.mul_nonneg (Int.sub_nonneg.mpr hwc) (Int.sub_nonneg.mpr hpm)
  exact Int.sub_nonneg.mp hd

theorem power_monotone_w {pIdle pMax w1 w2 c : Int} (hpm : pIdle <= pMax) (hw : w1 <= w2) :
    powerNum pIdle pMax w1 c <= powerNum pIdle pMax w2 c := by
  have hd : 0 <= powerNum pIdle pMax w2 c - powerNum pIdle pMax w1 c := by
    rw [power_diff]
    exact Int.mul_nonneg (Int.sub_nonneg.mpr hw) (Int.sub_nonneg.mpr hpm)
  exact Int.sub_nonneg.mp hd

theorem power_nonneg {pIdle pMax w c : Int}
    (hp : 0 <= pIdle) (hpm : pIdle <= pMax) (hw : 0 <= w) (hc : 0 <= c) :
    0 <= powerNum pIdle pMax w c := by
  exact Int.le_trans (Int.mul_nonneg hp hc) (power_ge_idle hpm hw)

theorem power_midpoint_double (pIdle pMax c : Int) :
    powerNum pIdle pMax c (c + c) = (pIdle + pMax) * c := by
  unfold powerNum
  rw [Int.mul_add pIdle c c, Int.mul_sub c pMax pIdle, Int.mul_comm c pMax, Int.mul_comm c pIdle]
  rw [Int.sub_eq_add_neg, Int.add_assoc (pIdle * c) (pIdle * c) (pMax * c + -(pIdle * c))]
  rw [Int.add_comm (pMax * c) (-(pIdle * c)), ← Int.add_assoc (pIdle * c) (-(pIdle * c)) (pMax * c)]
  rw [Int.add_right_neg, Int.zero_add, ← Int.add_mul pIdle pMax c]

theorem power_flat_span (p w c : Int) : powerNum p p w c = p * c := by
  unfold powerNum
  rw [Int.sub_self, Int.mul_zero, Int.add_zero]

theorem power_cap_monotone {pIdle pMax w c1 c2 : Int} (hp : 0 <= pIdle) (hc : c1 <= c2) :
    powerNum pIdle pMax w c1 <= powerNum pIdle pMax w c2 := by
  unfold powerNum
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_left hc hp) (w * (pMax - pIdle))

theorem tpc_sum_nonneg {rnp tnp enp osnp : Int}
    (h1 : 0 <= rnp) (h2 : 0 <= tnp) (h3 : 0 <= enp) (h4 : 0 <= osnp) :
    0 <= tpcSum rnp tnp enp osnp := by
  unfold tpcSum
  exact Int.add_nonneg (Int.add_nonneg (Int.add_nonneg h1 h2) h3) h4

theorem tpc_ge_rnp {rnp tnp enp osnp : Int} (h2 : 0 <= tnp) (h3 : 0 <= enp) (h4 : 0 <= osnp) :
    rnp <= tpcSum rnp tnp enp osnp := by
  unfold tpcSum
  exact Int.le_trans (Int.le_add_of_nonneg_right h2)
    (Int.le_trans (Int.le_add_of_nonneg_right h3) (Int.le_add_of_nonneg_right h4))

theorem tpc_ge_osnp {rnp tnp enp osnp : Int} (h1 : 0 <= rnp) (h2 : 0 <= tnp) (h3 : 0 <= enp) :
    osnp <= tpcSum rnp tnp enp osnp := by
  unfold tpcSum
  exact Int.le_add_of_nonneg_left (Int.add_nonneg (Int.add_nonneg h1 h2) h3)

theorem tpc_monotone_rnp {r1 r2 tnp enp osnp : Int} (h : r1 <= r2) :
    tpcSum r1 tnp enp osnp <= tpcSum r2 tnp enp osnp := by
  unfold tpcSum
  exact Int.add_le_add_right (Int.add_le_add_right (Int.add_le_add_right h tnp) enp) osnp

theorem tpc_monotone_tnp {rnp t1 t2 enp osnp : Int} (h : t1 <= t2) :
    tpcSum rnp t1 enp osnp <= tpcSum rnp t2 enp osnp := by
  unfold tpcSum
  exact Int.add_le_add_right (Int.add_le_add_right (Int.add_le_add_left h rnp) enp) osnp

theorem tpc_monotone_enp {rnp tnp e1 e2 osnp : Int} (h : e1 <= e2) :
    tpcSum rnp tnp e1 osnp <= tpcSum rnp tnp e2 osnp := by
  unfold tpcSum
  exact Int.add_le_add_right (Int.add_le_add_left h (rnp + tnp)) osnp

theorem tpc_monotone_osnp {rnp tnp enp o1 o2 : Int} (h : o1 <= o2) :
    tpcSum rnp tnp enp o1 <= tpcSum rnp tnp enp o2 := by
  unfold tpcSum
  exact Int.add_le_add_left h (rnp + tnp + enp)

theorem tpc_scale (k rnp tnp enp osnp : Int) :
    tpcSum (k * rnp) (k * tnp) (k * enp) (k * osnp) = k * tpcSum rnp tnp enp osnp := by
  unfold tpcSum
  rw [← Int.mul_add, ← Int.mul_add, ← Int.mul_add]

theorem tpc_zero_all : tpcSum 0 0 0 0 = 0 := rfl

theorem tpc_add (r1 t1 e1 o1 r2 t2 e2 o2 : Int) :
    tpcSum (r1 + r2) (t1 + t2) (e1 + e2) (o1 + o2) =
      tpcSum r1 t1 e1 o1 + tpcSum r2 t2 e2 o2 := by
  unfold tpcSum
  have h1 : (r1 + r2) + (t1 + t2) = (r1 + t1) + (r2 + t2) := by
    rw [Int.add_assoc r1 r2 (t1 + t2), Int.add_comm r2 (t1 + t2), Int.add_assoc t1 t2 r2]
    rw [← Int.add_assoc r1 t1 (t2 + r2), Int.add_comm t2 r2]
  rw [h1]
  have h2 : ((r1 + t1) + (r2 + t2)) + (e1 + e2) = ((r1 + t1) + e1) + ((r2 + t2) + e2) := by
    rw [Int.add_assoc (r1 + t1) (r2 + t2) (e1 + e2), Int.add_comm (r2 + t2) (e1 + e2)]
    rw [Int.add_assoc e1 e2 (r2 + t2), ← Int.add_assoc (r1 + t1) e1 (e2 + (r2 + t2))]
    rw [Int.add_comm e2 (r2 + t2)]
  rw [h2]
  rw [Int.add_assoc (r1 + t1 + e1) (r2 + t2 + e2) (o1 + o2), Int.add_comm (r2 + t2 + e2) (o1 + o2)]
  rw [Int.add_assoc o1 o2 (r2 + t2 + e2), ← Int.add_assoc (r1 + t1 + e1) o1 (o2 + (r2 + t2 + e2))]
  rw [Int.add_comm o2 (r2 + t2 + e2)]

end IotFogLinearPowerTradeoff
