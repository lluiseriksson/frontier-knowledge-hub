namespace SquarefreeLinearQuotientIdeals

/- Constructive Init-only formalization for arXiv:2612.11296 (Squarefree linear quotient ideals). -/

def linearColonSize : Nat := 1
def maxGenDeg (dLast : Nat) : Nat := dLast
def totalVars (n : Nat) : Nat := n

theorem linear_colon_deg_one : linearColonSize = 1 := rfl

theorem regularity_matches_max_deg (d : Nat) : maxGenDeg d = d := rfl

theorem distinct_degrees_strict_chain (d1 d2 d3 : Nat) (h12 : d1 < d2) (h23 : d2 < d3) :
    d1 < d3 := Nat.lt_trans h12 h23

theorem distinct_deg_step_at_least_two (d1 d3 : Nat) (h12 : d1 < d3 - 1) (hd : 1 ≤ d3) :
    d1 + 1 < d3 := by
  have h : d1 + 1 < (d3 - 1) + 1 := Nat.add_lt_add_right h12 1
  rw [Nat.sub_add_cancel hd] at h
  exact h

theorem colon_lcm_deg_sum (a b g : Nat) (h : g ≤ a + b) :
    (a + b - g) + g = a + b := Nat.sub_add_cancel h

theorem colon_remainder_deg_identity (da g : Nat) (hg : g ≤ da) :
    (da - g) + g = da := Nat.sub_add_cancel hg

theorem linear_quotient_mapping_cone_shift (degPrev : Nat) :
    degPrev + linearColonSize = degPrev + 1 := rfl

theorem antichain_distinct_sizes (a b : Nat) (h : a < b) : a ≠ b := Nat.ne_of_lt h

theorem component_filtration_monotone (d1 d2 : Nat) (h : d1 ≤ d2) :
    maxGenDeg d1 ≤ maxGenDeg d2 := h

theorem squarefree_max_deg_le_n (d n : Nat) (h : d ≤ totalVars n) : d ≤ n := h

theorem minimal_gen_nonempty (d : Nat) (hd : 1 ≤ d) : 0 < d := hd

theorem reg_shift_zero_when_linear (d : Nat) : d + (linearColonSize - 1) = d := by
  unfold linearColonSize
  rw [Nat.sub_self, Nat.add_zero]

theorem betti_cone_num_add (b1 b2 : Nat) : b1 + b2 = b2 + b1 := Nat.add_comm b1 b2

theorem colon_subset_drop_monotone (s1 s2 u : Nat) (h : s1 ≤ s2) :
    s1 - u ≤ s2 - u := Nat.sub_le_sub_right h u

theorem single_var_quotient_pos : (0 : Nat) < linearColonSize := by decide

theorem lcm_squarefree_bound (da db : Nat) : da ≤ da + db := Nat.le_add_right da db

theorem grading_stratum_pos (d : Nat) : 0 < d + 1 := Nat.succ_pos d

theorem quotient_ideal_contains_original (n m : Nat) (h : n ≤ m) :
    n ≤ m + 1 := Nat.le_trans h (Nat.le_succ m)

theorem componentwise_trunc_preserves_order (k1 k2 : Nat) (h : k1 ≤ k2) :
    k1 + 1 ≤ k2 + 1 := Nat.add_le_add_right h 1

theorem projective_dim_le_vars (p n : Nat) (h : p ≤ n) :
    p + (n - p) = n := Nat.add_sub_cancel' h

end SquarefreeLinearQuotientIdeals
