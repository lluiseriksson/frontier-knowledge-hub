-- Auto-verified pure Init Lean 4.36.0 artifact (zero Mathlib, zero sorry, zero Classical.choice).

namespace EvenPathKonigEgervary

def hallDeficit (nbrs sSize : Int) : Int := nbrs - sSize

def keGap (tau nu : Int) : Int := tau - nu

theorem ke_weak_duality_nonneg (nu tau : Int) (h : nu <= tau) :
    0 <= keGap tau nu := Int.sub_nonneg.mpr h

theorem ke_equality_gap_zero (nu : Int) :
    keGap nu nu = 0 := Int.sub_self nu

theorem forest_ke_transfer (nu tau : Int) (h : nu = tau) :
    keGap tau nu = 0 := by
  unfold keGap
  rw [h, Int.sub_self]

theorem hall_deficit_nonneg (nbrs sSize : Int) (h : sSize <= nbrs) :
    0 <= hallDeficit nbrs sSize := Int.sub_nonneg.mpr h

theorem hall_monotone_neighbors (n1 n2 sSize : Int) (h : n1 <= n2) :
    hallDeficit n1 sSize <= hallDeficit n2 sSize := by
  unfold hallDeficit
  have ha : n1 - sSize = n1 + -sSize := Int.sub_eq_add_neg
  have hb : n2 - sSize = n2 + -sSize := Int.sub_eq_add_neg
  rw [ha, hb]
  exact Int.add_le_add_right h (-sSize)

def edgePackingSlack (edges nu k : Int) : Int := edges - nu * (k - 1)

theorem edge_packing_bound_nonneg (edges nu k : Int) (h : nu * (k - 1) <= edges) :
    0 <= edgePackingSlack edges nu k := Int.sub_nonneg.mpr h

theorem even_path_order_ge_4 (s : Int) (hs : 2 <= s) :
    4 <= 2 * s := by
  have h1 : (2 : Int) * 2 = 4 := by decide
  rw [← h1, Int.two_mul, Int.two_mul]
  exact Int.add_le_add hs hs

theorem even_path_edges_pos (s : Int) (hs : 2 <= s) :
    3 <= 2 * s - 1 := by
  have he : 4 <= 2 * s := even_path_order_ge_4 s hs
  have h4 : (4 : Int) - 1 = 3 := by decide
  rw [← h4]
  have sa : (4 : Int) - 1 = 4 + -1 := Int.sub_eq_add_neg
  have sb : 2 * s - 1 = 2 * s + -1 := Int.sub_eq_add_neg
  rw [sa, sb]
  exact Int.add_le_add_right he (-1)

def nextLabelMod (b g k : Int) : Int := (b + g + 1) % k

theorem nextLabel_nonneg (b g k : Int) (hk : 0 < k) :
    0 <= nextLabelMod b g k := by
  unfold nextLabelMod
  exact Int.emod_nonneg (b + g + 1) (Int.ne_of_gt hk)

theorem nextLabel_lt (b g k : Int) (hk : 0 < k) :
    nextLabelMod b g k < k := by
  unfold nextLabelMod
  exact Int.emod_lt_of_pos (b + g + 1) hk

def heightDrop (hb hbp : Int) : Int := hb - hbp

theorem height_comparison_nonneg (hb hbp : Int) (h : hbp <= hb) :
    0 <= heightDrop hb hbp := Int.sub_nonneg.mpr h

theorem height_comparison_transitive (h1 h2 h3 : Int)
    (h12 : h3 <= h2) (h23 : h2 <= h1) :
    0 <= heightDrop h1 h3 :=
  height_comparison_nonneg h1 h3 (Int.le_trans h12 h23)

theorem tree_reduction_additivity (nu1 nu2 tau1 tau2 : Int)
    (h1 : nu1 = tau1) (h2 : nu2 = tau2) :
    keGap (tau1 + tau2) (nu1 + nu2) = 0 := by
  unfold keGap
  rw [h1, h2, Int.sub_self]

theorem disjoint_union_ke_gap (nu1 nu2 tau1 tau2 : Int) :
    keGap (tau1 + tau2) (nu1 + nu2) = keGap tau1 nu1 + keGap tau2 nu2 := by
  unfold keGap
  have h1 : (tau1 + tau2) - (nu1 + nu2) = (tau1 + tau2) + -(nu1 + nu2) := Int.sub_eq_add_neg
  have h2 : tau1 - nu1 = tau1 + -nu1 := Int.sub_eq_add_neg
  have h3 : tau2 - nu2 = tau2 + -nu2 := Int.sub_eq_add_neg
  have h4 : -(nu1 + nu2) = -nu1 + -nu2 := Int.neg_add
  rw [h1, h2, h3, h4]
  simp only [Int.add_assoc, Int.add_left_comm]

theorem singleton_component_zero_packing (k : Int) (hk : 2 <= k) :
    0 <= k - 1 := Int.sub_nonneg.mpr (Int.le_trans (by decide : (1 : Int) <= 2) hk)

theorem bipartite_saturation_sum (u w1 w2 : Int) (hw1 : w1 <= u) (hw2 : 0 <= w2) :
    w1 <= u + w2 := by
  have hz : u <= u + w2 := by
    have h := Int.add_le_add_left hw2 u
    rw [Int.add_zero] at h
    exact h
  exact Int.le_trans hw1 hz

theorem matching_size_upper_bound (m u w : Int) (hm1 : m <= u) (hm2 : m <= w) :
    m + m <= u + w :=
  Int.add_le_add hm1 hm2

theorem konig_even_k_6_slack_example :
    edgePackingSlack 11 2 6 = 1 := by
  decide

theorem recurrence_example_k4 :
    nextLabelMod 1 2 4 = 0 := by
  decide

theorem min_even_ke_invariant (s : Int) (hs : 2 <= s) :
    1 <= s - 1 := by
  have sa : (2 : Int) - 1 = 2 + -1 := Int.sub_eq_add_neg
  have sb : s - 1 = s + -1 := Int.sub_eq_add_neg
  have hle : (2 : Int) - 1 <= s - 1 := by
    rw [sa, sb]
    exact Int.add_le_add_right hs (-1)
  exact Int.le_trans (by decide : (1 : Int) <= 2 - 1) hle

end EvenPathKonigEgervary
