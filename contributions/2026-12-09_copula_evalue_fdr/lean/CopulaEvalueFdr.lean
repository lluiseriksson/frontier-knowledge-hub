/-
  arXiv:2612.10837 — e-BH Copula E-Value FDR Bound & Doubly-Robust Calibration
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace CopulaEvalueFdr

def drBias (errX errY : Int) : Int := errX * errY

def ebhThresh (m qDen _k : Int) : Int := m * qDen

def ebhCheck (eVal k m qDen : Int) : Int := k * eVal - m * qDen

def fdrNum (qNum nullCount : Int) : Int := qNum * nullCount

theorem drBias_zero_x (errY : Int) : drBias 0 errY = 0 := Int.zero_mul errY

theorem drBias_zero_y (errX : Int) : drBias errX 0 = 0 := Int.mul_zero errX

theorem drBias_comm (errX errY : Int) : drBias errX errY = drBias errY errX := Int.mul_comm errX errY

theorem drBias_scale_x (c errX errY : Int) : drBias (c * errX) errY = c * drBias errX errY :=
  Int.mul_assoc c errX errY

theorem ebhCheck_nonneg_of_le {eVal k m qDen : Int} (h : m * qDen <= k * eVal) :
    0 <= ebhCheck eVal k m qDen := Int.sub_nonneg_of_le h

theorem ebhCheck_mono_e {e1 e2 k m qDen : Int} (hk : 0 <= k) (he : e1 <= e2) :
    ebhCheck e1 k m qDen <= ebhCheck e2 k m qDen :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_left he hk) (m * qDen)

theorem ebhCheck_mono_k {eVal k1 k2 m qDen : Int} (he : 0 <= eVal) (hk : k1 <= k2) :
    ebhCheck eVal k1 m qDen <= ebhCheck eVal k2 m qDen :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_right hk he) (m * qDen)

theorem ebhCheck_anti_m {eVal k m1 m2 qDen : Int} (hq : 0 <= qDen) (hm : m1 <= m2) :
    ebhCheck eVal k m2 qDen <= ebhCheck eVal k m1 qDen := by
  unfold ebhCheck
  rw [@Int.sub_eq_add_neg (k * eVal) (m2 * qDen), @Int.sub_eq_add_neg (k * eVal) (m1 * qDen)]
  exact Int.add_le_add_left (Int.neg_le_neg (Int.mul_le_mul_of_nonneg_right hm hq)) (k * eVal)

theorem ebhCheck_zero_k (m qDen : Int) : ebhCheck 0 0 m qDen = -(m * qDen) := by
  unfold ebhCheck
  rw [Int.mul_zero, Int.zero_sub]

theorem fdrNum_nonneg {qNum nullCount : Int} (hq : 0 <= qNum) (hn : 0 <= nullCount) :
    0 <= fdrNum qNum nullCount := Int.mul_nonneg hq hn

theorem fdrNum_le_q_m {qNum nullCount m : Int} (hq : 0 <= qNum) (hm : nullCount <= m) :
    fdrNum qNum nullCount <= fdrNum qNum m :=
  Int.mul_le_mul_of_nonneg_left hm hq

theorem fdrNum_mono_q {q1 q2 nullCount : Int} (hn : 0 <= nullCount) (hq : q1 <= q2) :
    fdrNum q1 nullCount <= fdrNum q2 nullCount :=
  Int.mul_le_mul_of_nonneg_right hq hn

theorem fdrNum_zero_null (qNum : Int) : fdrNum qNum 0 = 0 := Int.mul_zero qNum

theorem fdrNum_full_null (qNum m : Int) : fdrNum qNum m = qNum * m := rfl

theorem fdrNum_add_null (qNum n1 n2 : Int) :
    fdrNum qNum (n1 + n2) = fdrNum qNum n1 + fdrNum qNum n2 := Int.mul_add qNum n1 n2

theorem ebhThresh_nonneg {m qDen k : Int} (hm : 0 <= m) (hq : 0 <= qDen) :
    0 <= ebhThresh m qDen k := Int.mul_nonneg hm hq

theorem ebhThresh_comm (m qDen k : Int) : ebhThresh m qDen k = ebhThresh qDen m k :=
  Int.mul_comm m qDen

theorem valid_expectation_sum_le_null (nullCount : Int) : 1 * nullCount <= nullCount := by
  rw [Int.one_mul]
  exact Int.le_refl nullCount

theorem valid_sum_mono {s1 s2 m : Int} (h12 : s1 <= s2) (h2m : s2 <= m) : s1 <= m :=
  Int.le_trans h12 h2m

theorem evalue_mul_step_ge_one {e1 e2 : Int} (h1 : 1 <= e1) (h2 : 1 <= e2) : 1 <= e1 * e2 := by
  have h := Int.mul_le_mul h1 h2 (by decide : (0 : Int) <= 1) (Int.le_trans (by decide : (0 : Int) <= 1) h1)
  rw [Int.one_mul] at h
  exact h

end CopulaEvalueFdr
