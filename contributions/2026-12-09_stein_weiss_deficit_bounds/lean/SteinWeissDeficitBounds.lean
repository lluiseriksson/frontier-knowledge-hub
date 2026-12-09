/-
  arXiv:2612.10849 — k-Linear Stein-Weiss Deficit & Scaling Compatibility Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace SteinWeissDeficitBounds

def conjDualSum (l1 l2 : Int) : Int := l1 + l2

def deficitB (lSum bSum : Int) : Int := lSum - bSum

def deficitA (lSum dSum bSum : Int) : Int := lSum - dSum - bSum

def scaleGap (alpha beta lam l1 l2 : Int) : Int := (alpha + beta + lam) - (l1 + l2)

theorem conjDualSum_comm (l1 l2 : Int) : conjDualSum l1 l2 = conjDualSum l2 l1 :=
  Int.add_comm l1 l2

theorem conjDualSum_nonneg {l1 l2 : Int} (h1 : 0 <= l1) (h2 : 0 <= l2) : 0 <= conjDualSum l1 l2 :=
  Int.add_nonneg h1 h2

theorem conjDualSum_mono {a1 a2 b1 b2 : Int} (ha : a1 <= a2) (hb : b1 <= b2) :
    conjDualSum a1 b1 <= conjDualSum a2 b2 := Int.add_le_add ha hb

theorem deficitB_nonneg_of_le {lSum bSum : Int} (h : bSum <= lSum) : 0 <= deficitB lSum bSum :=
  Int.sub_nonneg_of_le h

theorem deficitB_self (lSum : Int) : deficitB lSum lSum = 0 := Int.sub_self lSum

theorem deficitB_zero_off (lSum : Int) : deficitB lSum 0 = lSum := Int.sub_zero lSum

theorem deficitB_mono_L {l1 l2 bSum : Int} (h : l1 <= l2) : deficitB l1 bSum <= deficitB l2 bSum :=
  Int.sub_le_sub_right h bSum

theorem deficitB_anti_B {lSum b1 b2 : Int} (hb : b1 <= b2) : deficitB lSum b2 <= deficitB lSum b1 := by
  unfold deficitB
  rw [@Int.sub_eq_add_neg lSum b2, @Int.sub_eq_add_neg lSum b1]
  exact Int.add_le_add_left (Int.neg_le_neg hb) lSum

theorem deficitA_eq_sub_b (lSum dSum bSum : Int) :
    deficitA lSum dSum bSum = deficitB lSum bSum - dSum := by
  unfold deficitA deficitB
  rw [@Int.sub_eq_add_neg lSum dSum, @Int.sub_eq_add_neg (lSum + -dSum) bSum]
  rw [@Int.sub_eq_add_neg lSum bSum, @Int.sub_eq_add_neg (lSum + -bSum) dSum]
  rw [Int.add_assoc lSum (-dSum) (-bSum), Int.add_comm (-dSum) (-bSum), <- Int.add_assoc lSum (-bSum) (-dSum)]

theorem deficitA_le_deficitB {lSum dSum bSum : Int} (hd : 0 <= dSum) :
    deficitA lSum dSum bSum <= deficitB lSum bSum := by
  rw [deficitA_eq_sub_b]
  rw [@Int.sub_eq_add_neg (deficitB lSum bSum) dSum]
  have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg hd) (deficitB lSum bSum)
  rw [Int.add_zero] at h
  exact h

theorem deficitA_zero_diag (lSum bSum : Int) : deficitA lSum 0 bSum = deficitB lSum bSum := by
  unfold deficitA deficitB
  rw [Int.sub_zero]

theorem deficitA_nonneg_of_le {lSum dSum bSum : Int} (h : dSum <= deficitB lSum bSum) :
    0 <= deficitA lSum dSum bSum := by
  rw [deficitA_eq_sub_b]
  exact Int.sub_nonneg_of_le h

theorem deficitA_mono_L {l1 l2 dSum bSum : Int} (h : l1 <= l2) :
    deficitA l1 dSum bSum <= deficitA l2 dSum bSum :=
  Int.sub_le_sub_right (Int.sub_le_sub_right h dSum) bSum

theorem deficitA_anti_D {lSum d1 d2 bSum : Int} (hd : d1 <= d2) :
    deficitA lSum d2 bSum <= deficitA lSum d1 bSum := by
  rw [deficitA_eq_sub_b, deficitA_eq_sub_b]
  rw [@Int.sub_eq_add_neg (deficitB lSum bSum) d2, @Int.sub_eq_add_neg (deficitB lSum bSum) d1]
  exact Int.add_le_add_left (Int.neg_le_neg hd) (deficitB lSum bSum)

theorem deficitA_anti_B {lSum dSum b1 b2 : Int} (hb : b1 <= b2) :
    deficitA lSum dSum b2 <= deficitA lSum dSum b1 := by
  unfold deficitA
  rw [@Int.sub_eq_add_neg (lSum - dSum) b2, @Int.sub_eq_add_neg (lSum - dSum) b1]
  exact Int.add_le_add_left (Int.neg_le_neg hb) (lSum - dSum)

theorem scaleGap_zero_of_eq {alpha beta lam l1 l2 : Int} (h : alpha + beta + lam = l1 + l2) :
    scaleGap alpha beta lam l1 l2 = 0 := by
  unfold scaleGap
  rw [h, Int.sub_self]

theorem scaleGap_swap_ab (alpha beta lam l1 l2 : Int) :
    scaleGap alpha beta lam l1 l2 = scaleGap beta alpha lam l1 l2 := by
  unfold scaleGap
  rw [Int.add_comm alpha beta]

theorem local_compat_pos {a iCap : Int} (h : a < iCap) : 0 < iCap - a :=
  Int.sub_pos.mpr h

theorem global_compat_pos {iCap a b : Int} (h : iCap < a + b) : 0 < (a + b) - iCap :=
  Int.sub_pos.mpr h

theorem compat_off_pos {a iCap b : Int} (h1 : a < iCap) (h2 : iCap < a + b) : 0 < b := by
  have h12 := Int.lt_trans h1 h2
  have hs := Int.add_lt_add_left h12 (-a)
  rw [<- Int.add_assoc (-a) a b, Int.add_left_neg, Int.zero_add] at hs
  exact hs

end SteinWeissDeficitBounds
