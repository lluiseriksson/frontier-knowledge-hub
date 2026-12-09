/-
  arXiv:2612.10817 — Uncertain Step-Dependency DAG Reachability & Rollback Union Bounds
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace UncertainDagReachBound

def survProd2 (p1 p2 : Int) : Int := (1 - p1) * (1 - p2)

def reachCombine (p1 p2 : Int) : Int := 1 - survProd2 p1 p2

def missBudgetGap (delta r1 r2 : Int) : Int := delta - (r1 + r2)

def margGain (survS qAdd : Int) : Int := survS * qAdd

theorem survProd2_nonneg {p1 p2 : Int} (h1 : p1 <= 1) (h2 : p2 <= 1) :
    0 <= survProd2 p1 p2 :=
  Int.mul_nonneg (Int.sub_nonneg_of_le h1) (Int.sub_nonneg_of_le h2)

theorem survProd2_le_one {p1 p2 : Int} (h01 : 0 <= p1) (_h11 : p1 <= 1) (h02 : 0 <= p2) (h12 : p2 <= 1) :
    survProd2 p1 p2 <= 1 := by
  unfold survProd2
  have a1 : 1 - p1 <= 1 := by
    rw [@Int.sub_eq_add_neg 1 p1]
    have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg h01) 1
    rw [Int.add_zero] at h
    exact h
  have a2 : 1 - p2 <= 1 := by
    rw [@Int.sub_eq_add_neg 1 p2]
    have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg h02) 1
    rw [Int.add_zero] at h
    exact h
  have hmul := Int.mul_le_mul a1 a2 (Int.sub_nonneg_of_le h12) (by decide : (0 : Int) <= 1)
  rw [Int.one_mul] at hmul
  exact hmul

theorem survProd2_comm (p1 p2 : Int) : survProd2 p1 p2 = survProd2 p2 p1 :=
  Int.mul_comm (1 - p1) (1 - p2)

theorem survProd2_zero (p2 : Int) : survProd2 0 p2 = 1 - p2 := by
  unfold survProd2
  rw [Int.sub_zero, Int.one_mul]

theorem survProd2_one (p2 : Int) : survProd2 1 p2 = 0 := by
  unfold survProd2
  rw [Int.sub_self, Int.zero_mul]

theorem reachCombine_nonneg {p1 p2 : Int} (h01 : 0 <= p1) (h11 : p1 <= 1) (h02 : 0 <= p2) (h12 : p2 <= 1) :
    0 <= reachCombine p1 p2 :=
  Int.sub_nonneg_of_le (survProd2_le_one h01 h11 h02 h12)

theorem reachCombine_le_one {p1 p2 : Int} (h1 : p1 <= 1) (h2 : p2 <= 1) :
    reachCombine p1 p2 <= 1 := by
  unfold reachCombine
  rw [@Int.sub_eq_add_neg 1 (survProd2 p1 p2)]
  have h := Int.add_le_add_left (Int.neg_nonpos_of_nonneg (survProd2_nonneg h1 h2)) 1
  rw [Int.add_zero] at h
  exact h

theorem reachCombine_comm (p1 p2 : Int) : reachCombine p1 p2 = reachCombine p2 p1 := by
  unfold reachCombine
  rw [survProd2_comm]

theorem reachCombine_zero_left (p2 : Int) : reachCombine 0 p2 = p2 := by
  unfold reachCombine
  rw [survProd2_zero]
  rw [@Int.sub_eq_add_neg 1 (1 - p2), @Int.sub_eq_add_neg 1 p2, @Int.neg_add 1 (-p2), Int.neg_neg]
  rw [<- Int.add_assoc 1 (-1) p2, Int.add_right_neg, Int.zero_add]

theorem reachCombine_one_left (p2 : Int) : reachCombine 1 p2 = 1 := by
  unfold reachCombine
  rw [survProd2_one, Int.sub_zero]

theorem reachCombine_le_sum (p1 p2 : Int) :
    p1 * p2 + reachCombine p1 p2 = p1 + p2 := by
  unfold reachCombine survProd2
  rw [Int.sub_mul 1 p1 (1 - p2), Int.one_mul, Int.mul_sub p1 1 p2, Int.mul_one]
  rw [@Int.sub_eq_add_neg (1 - p2) (p1 - p1 * p2), @Int.sub_eq_add_neg p1 (p1 * p2)]
  rw [@Int.neg_add p1 (-(p1 * p2)), Int.neg_neg]
  rw [@Int.sub_eq_add_neg 1 ((1 - p2) + (-p1 + p1 * p2)), @Int.neg_add (1 - p2) (-p1 + p1 * p2)]
  rw [@Int.sub_eq_add_neg 1 p2, @Int.neg_add 1 (-p2), Int.neg_neg]
  rw [@Int.neg_add (-p1) (p1 * p2), Int.neg_neg]
  rw [<- Int.add_assoc 1 (-1 + p2) (p1 + -(p1 * p2)), <- Int.add_assoc 1 (-1) p2, Int.add_right_neg, Int.zero_add]
  rw [Int.add_comm p2 (p1 + -(p1 * p2))]
  rw [Int.add_assoc p1 (-(p1 * p2)) p2, Int.add_comm (-(p1 * p2)) p2, <- Int.add_assoc p1 p2 (-(p1 * p2))]
  rw [<- Int.add_assoc (p1 * p2) (p1 + p2) (-(p1 * p2)), Int.add_comm (p1 * p2) (p1 + p2)]
  rw [Int.add_assoc (p1 + p2) (p1 * p2) (-(p1 * p2)), Int.add_right_neg, Int.add_zero]

theorem reachCombine_le_sum_bound {p1 p2 : Int} (h1 : 0 <= p1) (h2 : 0 <= p2) :
    reachCombine p1 p2 <= p1 + p2 := by
  rw [<- reachCombine_le_sum p1 p2]
  have h := Int.add_le_add_right (Int.mul_nonneg h1 h2) (reachCombine p1 p2)
  rw [Int.zero_add] at h
  exact h

theorem missBudgetGap_nonneg_of_le {delta r1 r2 : Int} (h : r1 + r2 <= delta) :
    0 <= missBudgetGap delta r1 r2 := Int.sub_nonneg_of_le h

theorem missBudgetGap_mono_delta {d1 d2 r1 r2 : Int} (h : d1 <= d2) :
    missBudgetGap d1 r1 r2 <= missBudgetGap d2 r1 r2 := Int.sub_le_sub_right h (r1 + r2)

theorem missBudgetGap_anti_r1 {delta a1 a2 r2 : Int} (ha : a1 <= a2) :
    missBudgetGap delta a2 r2 <= missBudgetGap delta a1 r2 := by
  unfold missBudgetGap
  rw [@Int.sub_eq_add_neg delta (a2 + r2), @Int.sub_eq_add_neg delta (a1 + r2)]
  exact Int.add_le_add_left (Int.neg_le_neg (Int.add_le_add_right ha r2)) delta

theorem margGain_nonneg {survS qAdd : Int} (hs : 0 <= survS) (hq : 0 <= qAdd) :
    0 <= margGain survS qAdd := Int.mul_nonneg hs hq

theorem margGain_submodular {survT survS qAdd : Int} (hq : 0 <= qAdd) (hst : survT <= survS) :
    margGain survT qAdd <= margGain survS qAdd := Int.mul_le_mul_of_nonneg_right hst hq

theorem margGain_zero_cov (qAdd : Int) : margGain 0 qAdd = 0 := Int.zero_mul qAdd

theorem margGain_zero_add (survS : Int) : margGain survS 0 = 0 := Int.mul_zero survS

theorem reachCombine_mono_p1 {a1 a2 p2 : Int} (hp2 : p2 <= 1) (ha : a1 <= a2) :
    reachCombine a1 p2 <= reachCombine a2 p2 := by
  unfold reachCombine survProd2
  have hsub : 1 - a2 <= 1 - a1 := by
    rw [@Int.sub_eq_add_neg 1 a2, @Int.sub_eq_add_neg 1 a1]
    exact Int.add_le_add_left (Int.neg_le_neg ha) 1
  have hprod := Int.mul_le_mul_of_nonneg_right hsub (Int.sub_nonneg_of_le hp2)
  rw [@Int.sub_eq_add_neg 1 _, @Int.sub_eq_add_neg 1 _]
  exact Int.add_le_add_left (Int.neg_le_neg hprod) 1

end UncertainDagReachBound
