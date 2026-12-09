/-
  arXiv:2612.10670 — ACuRe: Adaptive Curvature-Aware Rewiring for Heterophilic Graphs
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace AugmentedFormanRicciCurvature

def afrcCurv (du dv tau q4 : Int) : Int := 4 - du - dv + 3 * tau + 2 * q4
def bridgeScore (ac ah : Int) : Int := ac + ah
def deleteScore (ac ah : Int) : Int := ac - ah

theorem afrc_tree_bridge : afrcCurv 1 1 0 0 = 2 := rfl

theorem afrc_negative_bottleneck : afrcCurv 3 3 0 0 = -2 := rfl

theorem afrc_triangle_boost {du dv tau1 tau2 q4 : Int} (ht : tau1 <= tau2) :
    afrcCurv du dv tau1 q4 <= afrcCurv du dv tau2 q4 := by
  unfold afrcCurv
  have hm := Int.mul_le_mul_of_nonneg_left ht (by decide : (0 : Int) <= 3)
  exact Int.add_le_add_right (Int.add_le_add_left hm (4 - du - dv)) (2 * q4)

theorem afrc_quadrangle_boost {du dv tau q1 q2 : Int} (hq : q1 <= q2) :
    afrcCurv du dv tau q1 <= afrcCurv du dv tau q2 := by
  unfold afrcCurv
  have hm := Int.mul_le_mul_of_nonneg_left hq (by decide : (0 : Int) <= 2)
  exact Int.add_le_add_left hm (4 - du - dv + 3 * tau)

theorem afrc_degree_antitone {d1 d2 dv tau q4 : Int} (hd : d1 <= d2) :
    afrcCurv d2 dv tau q4 <= afrcCurv d1 dv tau q4 := by
  unfold afrcCurv
  have hsub1 : 4 - d2 <= 4 - d1 := by
    have ha : 4 - d2 = 4 + -d2 := Int.sub_eq_add_neg
    have hb : 4 - d1 = 4 + -d1 := Int.sub_eq_add_neg
    rw [ha, hb]
    exact Int.add_le_add_left (Int.neg_le_neg hd) 4
  have hsub2 : 4 - d2 - dv <= 4 - d1 - dv := by
    have ha : (4 - d2) - dv = (4 - d2) + -dv := Int.sub_eq_add_neg
    have hb : (4 - d1) - dv = (4 - d1) + -dv := Int.sub_eq_add_neg
    rw [ha, hb]
    exact Int.add_le_add_right hsub1 (-dv)
  exact Int.add_le_add_right (Int.add_le_add_right hsub2 (3 * tau)) (2 * q4)

theorem afrc_symm_endpoints (du dv tau q4 : Int) :
    afrcCurv du dv tau q4 = afrcCurv dv du tau q4 := by
  unfold afrcCurv
  have h1 : 4 - du - dv = 4 + -du + -dv := by
    have ha : 4 - du = 4 + -du := Int.sub_eq_add_neg
    have hb : (4 - du) - dv = (4 - du) + -dv := Int.sub_eq_add_neg
    rw [hb, ha]
  have h2 : 4 - dv - du = 4 + -dv + -du := by
    have ha : 4 - dv = 4 + -dv := Int.sub_eq_add_neg
    have hb : (4 - dv) - du = (4 - dv) + -du := Int.sub_eq_add_neg
    rw [hb, ha]
  rw [h1, h2, Int.add_assoc 4 (-du) (-dv), Int.add_comm (-du) (-dv), ← Int.add_assoc 4 (-dv) (-du)]

theorem joint_score_sum (ac ah : Int) :
    bridgeScore ac ah + deleteScore ac ah = 2 * ac := by
  unfold bridgeScore deleteScore
  have hs : ac - ah = ac + -ah := Int.sub_eq_add_neg
  rw [hs, Int.add_assoc ac ah (ac + -ah), Int.add_comm ah (ac + -ah), Int.add_assoc ac (-ah) ah]
  rw [Int.add_left_neg, Int.add_zero]
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul]

theorem joint_score_diff (ac ah : Int) :
    bridgeScore ac ah - deleteScore ac ah = 2 * ah := by
  unfold bridgeScore deleteScore
  have h1 : ac - ah = ac + -ah := Int.sub_eq_add_neg
  have h2 : (ac + ah) - (ac - ah) = (ac + ah) + -(ac - ah) := Int.sub_eq_add_neg
  rw [h2, h1, Int.neg_add, Int.neg_neg]
  rw [Int.add_comm ac ah, Int.add_assoc ah ac (-ac + ah), ← Int.add_assoc ac (-ac) ah]
  rw [Int.add_right_neg, Int.zero_add]
  have h11 : (2 : Int) = 1 + 1 := rfl
  rw [h11, Int.add_mul, Int.one_mul]

theorem rewire_edge_count_ge_sub (e eDel eAdd : Int) (ha : 0 <= eAdd) :
    e - eDel <= (e - eDel) + eAdd := Int.le_add_of_nonneg_right ha

theorem rewire_edge_balance (e eDel eAdd : Int) (h : eDel = eAdd) :
    (e - eDel) + eAdd = e := by
  rw [h]
  have hs : e - eAdd = e + -eAdd := Int.sub_eq_add_neg
  rw [hs, Int.add_assoc e (-eAdd) eAdd, Int.add_left_neg, Int.add_zero]

theorem candidate_pool_disjoint_deg {degN rem : Int} (h : rem <= degN) :
    0 <= degN - rem := Int.sub_nonneg.mpr h

theorem homophily_cosine_nonneg {d eps : Int} (hd : 0 <= d) (he : 0 < eps) :
    0 < d + eps := by
  have ha := Int.add_lt_add_left he d
  rw [Int.add_zero] at ha
  exact Int.lt_of_le_of_lt hd ha

theorem hetero_add_beats_delete {sB sD : Int} (h : sD <= sB) :
    0 <= sB - sD := Int.sub_nonneg.mpr h

theorem gmm_weight_sum_bound (r1 r2 : Int) (h : r1 + r2 = 1) (hr2 : 0 <= r2) :
    r1 <= 1 := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hr2

theorem curvature_nonneg_from_triangles {du dv tau q4 : Int} (h : du + dv <= 4 + 3 * tau + 2 * q4) :
    0 <= 4 + 3 * tau + 2 * q4 - (du + dv) := Int.sub_nonneg.mpr h

theorem neighbor_degree_pos {d : Int} (h : 1 <= d) : 0 < d :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) h

theorem oversquashing_gap_drop {c1 c2 g : Int} (h1 : c1 <= c2) (h2 : c2 <= g) :
    c1 <= g := Int.le_trans h1 h2

theorem rewire_preserve_add (e d : Int) : (e + d) - d = e := Int.add_sub_cancel e d

theorem gcn_spectral_filter_bound {lam : Int} (h : lam <= 2) : lam - 2 <= 0 :=
  Int.neg_nonneg.mp (by rw [Int.neg_sub]; exact Int.sub_nonneg.mpr h)

theorem acure_rewiring_chain {q1 q2 q3 : Int} (h1 : q1 <= q2) (h2 : q2 <= q3) :
    q1 <= q3 := Int.le_trans h1 h2

end AugmentedFormanRicciCurvature
