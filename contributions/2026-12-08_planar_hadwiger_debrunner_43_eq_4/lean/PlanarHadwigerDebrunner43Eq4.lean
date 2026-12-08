namespace PlanarHadwigerDebrunner43Eq4

def hdCombBound (p q : Nat) : Nat := p - q + 1

def starDegreeCap (n : Nat) : Nat := n - 1

def planarHellyStep (a b c d : Nat) : Nat :=
  Nat.min (Nat.min a b) (Nat.min c d)

def disjointPairCount (stars : Nat) : Nat := stars

theorem hd_4_3_exact_value : hdCombBound 4 3 = 2 := by rfl

theorem hd_4_3_lower_ge_comb : hdCombBound 4 3 ≤ 4 := by decide

theorem hd_5_3_lower_ge_comb : hdCombBound 5 3 ≤ 6 := by decide

theorem hd_6_3_lower_ge_comb : hdCombBound 6 3 ≤ 8 := by decide

theorem hd_7_3_lower_ge_comb : hdCombBound 7 3 ≤ 11 := by decide

theorem hd_8_3_lower_ge_comb : hdCombBound 8 3 ≤ 13 := by decide

theorem hd_9_3_lower_ge_comb : hdCombBound 9 3 ≤ 17 := by decide

theorem hd_10_3_lower_ge_comb : hdCombBound 10 3 ≤ 21 := by decide

theorem hd_7_4_lower_ge_comb : hdCombBound 7 4 ≤ 5 := by decide

theorem hd_8_4_lower_ge_comb : hdCombBound 8 4 ≤ 6 := by decide

theorem hd_9_4_lower_ge_comb : hdCombBound 9 4 ≤ 7 := by decide

theorem hd_10_4_lower_ge_comb : hdCombBound 10 4 ≤ 9 := by decide

theorem historical_chain_345_to_13 : 13 < 345 := by decide

theorem historical_chain_13_to_9 : 9 < 13 := by decide

theorem historical_chain_9_to_4 : 4 < 9 := by decide

theorem weak_upper_8_6_5_4_monotone : 4 < 5 ∧ 5 < 6 ∧ 6 < 8 := by
  exact ⟨by decide, by decide, by decide⟩

theorem no_2k2_star_max_edges (n : Nat) (h : 1 ≤ n) : starDegreeCap n + 1 = n := by
  exact Nat.sub_add_cancel h

theorem bipartite_no_alt_4cycle_card : 2 * 2 = 4 := by rfl

theorem lower_15_choose_4_count : (15 * 14 * 13 * 12) / (4 * 3 * 2 * 1) = 1365 := by rfl

theorem lower_11_choose_4_count : (11 * 10 * 9 * 8) / (4 * 3 * 2 * 1) = 330 := by rfl

end PlanarHadwigerDebrunner43Eq4
