namespace GraphEvidenceChain3d

theorem evidence_chain_filter_le (p raw : Nat) (h : p <= raw) :
    0 <= raw - p := by
  have _h := h
  exact Nat.zero_le (raw - p)

theorem raw_view_subset_total (raw total : Nat) (h : raw <= total) :
    raw <= total + 1 :=
  Nat.le_trans h (Nat.le_succ total)

theorem chain_transitivity_views (p raw total : Nat) (h1 : p <= raw) (h2 : raw <= total) :
    p <= total :=
  Nat.le_trans h1 h2

theorem indicator_product_binary_zero (a : Nat) :
    a * 0 = 0 :=
  Nat.mul_zero a

theorem indicator_product_binary_one (a : Nat) :
    a * 1 = a :=
  Nat.mul_one a

theorem area_pos_with_eps (a eps : Int) (ha : 0 <= a) (he : 0 < eps) :
    0 < a + eps :=
  Int.lt_of_lt_of_le he (Int.le_add_of_nonneg_left ha)

theorem area_diff_nonneg (a1 a2 : Int) (h : a2 <= a1) :
    0 <= a1 - a2 :=
  Int.sub_nonneg_of_le h

theorem scale_symmetry_gap (a1 a2 : Int) :
    (a1 - a2) + (a2 - a1) = 0 := by
  have h1 : a2 + -a2 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have h2 : a1 + -a1 = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.add_assoc, ← Int.add_assoc (-a2) a2 (-a1), Int.add_comm (-a2) a2, h1, Int.zero_add]
  exact h2

theorem congruence_node_unique (n1 n2 n : Nat) (h1 : n1 = n) (h2 : n2 = n) :
    n1 = n2 := by
  rw [h1, h2]

theorem attribute_count_add (c1 c2 : Nat) :
    c1 + c2 = c2 + c1 :=
  Nat.add_comm c1 c2

theorem bounding_box_area_nonneg (w h : Int) (hw : 0 <= w) (hh : 0 <= h) :
    0 <= w * h :=
  Int.mul_nonneg hw hh

theorem chain_path_length_pos (k : Nat) :
    0 < k + 1 :=
  Nat.succ_pos k

theorem sub_obj_pair_symm (s o : Nat) :
    s + o = o + s :=
  Nat.add_comm s o

theorem verified_edge_budget (e1 e2 e3 : Nat) :
    (e1 + e2) + e3 = e1 + (e2 + e3) :=
  Nat.add_assoc e1 e2 e3

theorem area_ratio_monotone (a1 a2 eps : Int) (h : a1 <= a2) :
    a1 + eps <= a2 + eps :=
  Int.add_le_add_right h eps

theorem identity_node_ref_zero : (0 : Nat) + 0 = 0 := rfl

theorem evidence_score_nonneg (s1 s2 : Int) (h1 : 0 <= s1) (h2 : 0 <= s2) :
    0 <= s1 + s2 :=
  Int.add_nonneg h1 h2

theorem multi_view_discrepancy_triangle (a b c e1 e2 : Int)
    (h1 : a - b <= e1) (h2 : b - c <= e2) :
    a - c <= e1 + e2 := by
  have hs : (a - b) + (b - c) <= e1 + e2 := Int.add_le_add h1 h2
  have hb : b + -b = 0 := by rw [← Int.sub_eq_add_neg, Int.sub_self]
  have heq : (a - b) + (b - c) = a - c := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.add_assoc, ← Int.add_assoc (-b) b (-c), Int.add_comm (-b) b, hb, Int.zero_add]
  rw [heq] at hs
  exact hs

theorem relation_verified_cap (k n : Nat) (h : k <= n) :
    k <= n + k :=
  Nat.le_trans h (Nat.le_add_right n k)

theorem zero_area_diff_self (a : Int) :
    a - a = 0 :=
  Int.sub_self a

end GraphEvidenceChain3d
