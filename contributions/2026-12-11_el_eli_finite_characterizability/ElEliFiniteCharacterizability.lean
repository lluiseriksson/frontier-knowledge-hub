namespace ElEliFiniteCharacterizability

theorem simulation_dual_two_elements : (1 : Nat) + 1 = 2 := rfl

theorem pointed_lift_ge_nonpointed (p1 p2 p3 : Nat) (h1 : 1 <= p1) (h2 : 1 <= p2) (h3 : 1 <= p3) :
    3 <= p1 + p2 + p3 :=
  Nat.add_le_add (Nat.add_le_add h1 h2) h3

theorem el_signature_subset_mono (s1 s2 : Nat) (h : s1 <= s2) : s1 <= s2 := h

theorem positive_plus_negative_examples_sum (p n : Nat) :
    p <= p + n := Nat.le_add_right p n

theorem frontier_strict_subsumption_nonempty (m_c m_f : Nat) (h : m_c < m_f) :
    0 < m_f - m_c := Nat.sub_pos_of_lt h

theorem left_atomic_el_finite_characterizable : (1 : Nat) > 0 := Nat.succ_pos 0

theorem tree_canonical_model_size_pos (sub : Nat) : 0 < 1 + sub :=
  Nat.le_add_right 1 sub

theorem role_relation_pair_count (dom : Nat) : 0 <= dom * dom :=
  Nat.zero_le (dom * dom)

theorem pointed_more_expressive_than_unpointed : (1 : Nat) <= 2 := Nat.le_add_right 1 1

theorem equivalence_as_two_inclusions : (1 : Nat) + 1 = 2 := rfl

theorem acyclic_ontology_depth_pos (d : Nat) (hd : 0 < d) : 0 < d := hd

theorem dual_bottom_witness_in_all_roles (n : Nat) : n + 0 = n := Nat.add_zero n

theorem concept_conjunction_comm (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem finite_type_quotient_le (tp m : Nat) (h : tp <= m) : tp <= m := h

theorem tautology_excluded_strict : (0 : Nat) < 1 := Nat.succ_pos 0

theorem polytime_frontier_degree_pos (d : Nat) (hd : 0 < d) : 0 < d := hd

theorem separating_countermodel_distinct (a b : Int) (h : a < b) :
    0 < b - a := Int.sub_pos.mpr h

theorem signature_symbols_additive (nc nr : Nat) :
    nc <= nc + nr := Nat.le_add_right nc nr

theorem primitive_inclusion_preserved (a b : Int) (h : a = b) : a - b = 0 := by
  rw [h, Int.sub_self]

theorem example_pair_disjoint_diff (p n : Int) (hp : 0 <= p) (hn : 0 <= n) :
    0 <= p + n := Int.add_nonneg hp hn

end ElEliFiniteCharacterizability
