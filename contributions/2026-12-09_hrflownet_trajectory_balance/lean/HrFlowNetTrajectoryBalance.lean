/-
  arXiv:2612.10833 — HRFlowNet Hierarchical Reaction Trajectory Balance & Route Counting
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace HrFlowNetTrajectoryBalance

def trajBalDiff (z pF rVal pB : Int) : Int := z * pF - rVal * pB

def hierStepProb (pRxn pClust pLeaf : Int) : Int := pRxn * pClust * pLeaf

def routeTotal (rDeep rShort : Int) : Int := rDeep + rShort

def aggFlow (nRev zPf : Int) : Int := nRev * zPf

theorem hierStepProb_nonneg {pR pC pL : Int} (hr : 0 <= pR) (hc : 0 <= pC) (hl : 0 <= pL) :
    0 <= hierStepProb pR pC pL := Int.mul_nonneg (Int.mul_nonneg hr hc) hl

theorem hierStepProb_zero_rxn (pC pL : Int) : hierStepProb 0 pC pL = 0 := by
  unfold hierStepProb
  rw [Int.zero_mul, Int.zero_mul]

theorem hierStepProb_zero_leaf (pR pC : Int) : hierStepProb pR pC 0 = 0 := by
  unfold hierStepProb
  rw [Int.mul_zero]

theorem hierStepProb_mono_leaf {pR pC l1 l2 : Int} (hr : 0 <= pR) (hc : 0 <= pC) (hl : l1 <= l2) :
    hierStepProb pR pC l1 <= hierStepProb pR pC l2 :=
  Int.mul_le_mul_of_nonneg_left hl (Int.mul_nonneg hr hc)

theorem hierStepProb_scale_rxn (k pR pC pL : Int) :
    hierStepProb (k * pR) pC pL = k * hierStepProb pR pC pL := by
  unfold hierStepProb
  rw [Int.mul_assoc k pR pC, Int.mul_assoc k (pR * pC) pL]

theorem trajBalDiff_zero_iff_eq {z pF rVal pB : Int} (h : z * pF = rVal * pB) :
    trajBalDiff z pF rVal pB = 0 := by
  unfold trajBalDiff
  rw [h, Int.sub_self]

theorem trajBalDiff_mono_z {z1 z2 pF rVal pB : Int} (hp : 0 <= pF) (hz : z1 <= z2) :
    trajBalDiff z1 pF rVal pB <= trajBalDiff z2 pF rVal pB :=
  Int.sub_le_sub_right (Int.mul_le_mul_of_nonneg_right hz hp) (rVal * pB)

theorem trajBalDiff_anti_r {z pF r1 r2 pB : Int} (hp : 0 <= pB) (hr : r1 <= r2) :
    trajBalDiff z pF r2 pB <= trajBalDiff z pF r1 pB := by
  unfold trajBalDiff
  rw [@Int.sub_eq_add_neg (z * pF) (r2 * pB), @Int.sub_eq_add_neg (z * pF) (r1 * pB)]
  exact Int.add_le_add_left (Int.neg_le_neg (Int.mul_le_mul_of_nonneg_right hr hp)) (z * pF)

theorem trajBalDiff_zero_reward (z pF pB : Int) : trajBalDiff z pF 0 pB = z * pF := by
  unfold trajBalDiff
  rw [Int.zero_mul, Int.sub_zero]

theorem trajBalDiff_scale_z_r (k z pF rVal pB : Int) :
    trajBalDiff (k * z) pF (k * rVal) pB = k * trajBalDiff z pF rVal pB := by
  unfold trajBalDiff
  rw [Int.mul_assoc k z pF, Int.mul_assoc k rVal pB, <- Int.mul_sub k (z * pF) (rVal * pB)]

theorem routeTotal_comm (rDeep rShort : Int) : routeTotal rDeep rShort = routeTotal rShort rDeep :=
  Int.add_comm rDeep rShort

theorem routeTotal_nonneg {rDeep rShort : Int} (h1 : 0 <= rDeep) (h2 : 0 <= rShort) :
    0 <= routeTotal rDeep rShort := Int.add_nonneg h1 h2

theorem routeTotal_ge_deep {rDeep rShort : Int} (h2 : 0 <= rShort) :
    rDeep <= routeTotal rDeep rShort := by
  unfold routeTotal
  have h := Int.add_le_add_left h2 rDeep
  rw [Int.add_zero] at h
  exact h

theorem routeTotal_ge_short {rDeep rShort : Int} (h1 : 0 <= rDeep) :
    rShort <= routeTotal rDeep rShort := by
  unfold routeTotal
  have h := Int.add_le_add_right h1 rShort
  rw [Int.zero_add] at h
  exact h

theorem routeTotal_mono {d1 d2 s1 s2 : Int} (hd : d1 <= d2) (hs : s1 <= s2) :
    routeTotal d1 s1 <= routeTotal d2 s2 := Int.add_le_add hd hs

theorem aggFlow_nonneg {nRev zPf : Int} (hn : 0 <= nRev) (hz : 0 <= zPf) : 0 <= aggFlow nRev zPf :=
  Int.mul_nonneg hn hz

theorem aggFlow_single_route (zPf : Int) : aggFlow 1 zPf = zPf := Int.one_mul zPf

theorem aggFlow_mono_nRev {n1 n2 zPf : Int} (hz : 0 <= zPf) (hn : n1 <= n2) :
    aggFlow n1 zPf <= aggFlow n2 zPf := Int.mul_le_mul_of_nonneg_right hn hz

theorem aggFlow_mono_zPf {nRev z1 z2 : Int} (hn : 0 <= nRev) (hz : z1 <= z2) :
    aggFlow nRev z1 <= aggFlow nRev z2 := Int.mul_le_mul_of_nonneg_left hz hn

theorem aggFlow_add_routes (n1 n2 zPf : Int) :
    aggFlow (n1 + n2) zPf = aggFlow n1 zPf + aggFlow n2 zPf := Int.add_mul n1 n2 zPf

end HrFlowNetTrajectoryBalance
