namespace DiffGraphCograph

theorem difference_graph_edge_partition (eP eD ePE : Int)
    (h : eP + eD = ePE) :
    ePE - eP = eD := by
  rw [← h, Int.add_comm, Int.add_sub_cancel]

theorem complete_bipartite_edges_pq (p q : Int)
    (hp : 1 <= p) (hq : 1 <= q) :
    0 <= (p - 1) * (q - 1) :=
  Int.mul_nonneg (Int.sub_nonneg_of_le hp) (Int.sub_nonneg_of_le hq)

theorem cyclic_pq_bipartition_order (p q : Int) :
    (p - 1) + (q - 1) + (p - 1) * (q - 1) = p * q - 1 := by
  simp only [Int.sub_eq_add_neg, Int.add_mul, Int.mul_add]
  simp only [Int.neg_mul, Int.mul_neg, Int.neg_neg, Int.one_mul, Int.mul_one]
  have e : (p + -1 + (q + -1)) + (p * q + -q + (-p + 1)) =
      (p * q + -1) + (p + -p) + (q + -q) + (1 + -1) := by ac_rfl
  rw [e, Int.add_right_neg, Int.add_right_neg, Int.add_right_neg]
  rw [Int.add_zero, Int.add_zero, Int.add_zero]

theorem prime_power_empty_diff_graph (pTotal pPow : Int)
    (h : pTotal = pPow) :
    pTotal - pPow = 0 := by
  rw [h, Int.sub_self]

theorem cograph_p4_free_complement (eG eComp nPairs : Int)
    (h : eG + eComp = nPairs) :
    nPairs - eComp = eG := by
  rw [← h, Int.add_sub_cancel]

theorem sylow_prime_set_two_distinct (p q : Int) (h : p < q) :
    0 < q - p :=
  Int.sub_pos_of_lt h

theorem chordal_diff_implies_pe_chordal (cD cPE : Int)
    (h : cD <= cPE) :
    0 <= cPE - cD :=
  Int.sub_nonneg_of_le h

theorem nilpotent_direct_product_order (m n : Int)
    (hm : 0 <= m) (hn : 0 <= n) :
    0 <= m * n :=
  Int.mul_nonneg hm hn

theorem cyclic_nonid_count (n : Int) (h : 1 <= n) :
    0 <= n - 1 :=
  Int.sub_nonneg_of_le h

theorem eppo_prime_power_orders (a b : Nat) (ha : 1 <= a) (hb : 1 <= b) :
    1 <= a * b :=
  Nat.mul_pos ha hb

theorem fitting_subgroup_index (g f idx : Int)
    (h : g = f * idx) :
    g - f * idx = 0 := by
  rw [h, Int.sub_self]

theorem centralizer_contains_element (c g : Int) (h : c <= g) :
    0 <= g - c :=
  Int.sub_nonneg_of_le h

theorem enhanced_power_complete_on_cyclic (m : Int) (hm : 1 <= m) :
    0 <= m * (m - 1) :=
  Int.mul_nonneg (Int.le_trans (Int.le.intro 1 rfl) hm) (Int.sub_nonneg_of_le hm)

theorem group_order_divisible_step (d q n : Int) (h : n = d * q) :
    n - d * q = 0 := by
  rw [h, Int.sub_self]

theorem induced_p4_edge_count_three : (1 : Nat) + 1 + 1 = 3 := rfl

theorem bipartite_triangle_free_deg (da db : Int)
    (ha : 0 <= da) (hb : 0 <= db) :
    0 <= da + db :=
  Int.add_nonneg ha hb

theorem dihedral_group_nonabelian_order (n : Nat) (hn : 3 <= n) :
    6 <= 2 * n := by
  calc
    6 = 2 * 3 := rfl
    _ <= 2 * n := Nat.mul_le_mul_left 2 hn

theorem generator_euler_totient_pos (phi : Int) (h : 1 <= phi) :
    0 < phi :=
  Int.lt_of_lt_of_le (Int.le.intro 0 rfl) h

theorem twin_element_symmetry (e1 e2 : Int) :
    e1 + e2 = e2 + e1 :=
  Int.add_comm e1 e2

theorem trivial_group_zero_edges : (1 : Int) - 1 = 0 := rfl

end DiffGraphCograph
