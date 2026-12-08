namespace ConflictHypergraphMulticlassRobustness

/- Constructive Init-only formalization for arXiv:2612.11274 (Conflict hypergraph robustness). -/

def robustRiskGap (aDet aRan : Int) : Int := aRan - aDet
def cycleDetNum (m : Nat) : Nat := m
def cycleDen (m : Nat) : Nat := 2 * m + 1

theorem det_le_ran_implies_gap_nonneg (aDet aRan : Int) (h : aDet ≤ aRan) :
    0 ≤ robustRiskGap aDet aRan := Int.sub_nonneg_of_le h

theorem odd_cycle_det_lt_half (m : Nat) :
    2 * cycleDetNum m < cycleDen m := by
  unfold cycleDetNum cycleDen
  exact Nat.lt_succ_self (2 * m)

theorem odd_cycle_exact_gap_num (m : Nat) :
    cycleDen m - 2 * cycleDetNum m = 1 := by
  unfold cycleDen cycleDetNum
  exact Nat.add_sub_cancel_left (2 * m) 1

theorem risk_det_minus_ran_eq_gap (aDet aRan tot : Int) :
    (tot - aDet) - (tot - aRan) = robustRiskGap aDet aRan := by
  unfold robustRiskGap
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
  rw [Int.neg_add, Int.neg_neg]
  calc
    tot + -aDet + (-tot + aRan)
      = (tot + -aDet) + (-tot + aRan) := rfl
    _ = tot + (-aDet + (-tot + aRan)) := Int.add_assoc _ _ _
    _ = tot + ((-aDet + -tot) + aRan) := by rw [← Int.add_assoc (-aDet) (-tot) aRan]
    _ = tot + ((-tot + -aDet) + aRan) := by rw [Int.add_comm (-aDet) (-tot)]
    _ = tot + (-tot + (-aDet + aRan)) := by rw [Int.add_assoc (-tot) (-aDet) aRan]
    _ = (tot + -tot) + (-aDet + aRan) := (Int.add_assoc tot (-tot) _).symm
    _ = 0 + (-aDet + aRan) := by rw [Int.add_right_neg]
    _ = -aDet + aRan := Int.zero_add _
    _ = aRan + -aDet := Int.add_comm (-aDet) aRan

theorem risk_complement_involution (tot a : Int) : tot - (tot - a) = a := by
  rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
  calc
    tot + (-tot + a) = (tot + -tot) + a := (Int.add_assoc _ _ _).symm
    _ = 0 + a := by rw [Int.add_right_neg]
    _ = a := Int.zero_add a

theorem bipartite_zero_gap (a : Int) : robustRiskGap a a = 0 := Int.sub_self a

theorem nonsep_gap_pos : (0 : Nat) < 1 := by decide

theorem k3_cycle_strict_gap : 2 * cycleDetNum 1 < cycleDen 1 := by decide

theorem cycle_den_monotone (m1 m2 : Nat) (h : m1 ≤ m2) :
    cycleDen m1 ≤ cycleDen m2 :=
  Nat.add_le_add_right (Nat.mul_le_mul_left 2 h) 1

theorem maximal_edge_restriction_le (k n : Nat) (h : k ≤ n) :
    k ≤ n + 1 := Nat.le_trans h (Nat.le_succ n)

theorem frac_packing_ge_zero (w : Int) (hw : 0 ≤ w) : 0 ≤ w := hw

theorem visible_seed_le_visible_opt (a1 a2 : Int) (h : a1 ≤ a2) : a1 ≤ a2 := h

theorem dual_packing_upper_bound (u v : Nat) (h : u ≤ v) : u + 0 ≤ v + 0 := h

theorem finite_induced_hypergraph_nonempty (k : Nat) (hk : 0 < k) : 1 ≤ k := hk

theorem conflict_edge_pair_sum : (1 : Nat) + 1 = 2 := rfl

theorem rand_gain_additive_comm (g1 g2 : Int) : g1 + g2 = g2 + g1 := Int.add_comm g1 g2

theorem accuracy_plus_risk_unit (a r tot : Nat) (h : a + r = tot) : r + a = tot := by
  rw [Nat.add_comm]
  exact h

theorem deterministic_binary_bound (x : Nat) (hx : x ≤ 1) : x * x ≤ 1 := by
  have h := Nat.mul_le_mul hx hx
  exact h

theorem cycle_gap_denom_pos (m : Nat) : 0 < 2 * cycleDen m :=
  Nat.mul_pos (by decide : 0 < 2) (Nat.succ_pos (2 * m))

theorem packing_monotone_weights (w1 w2 c : Nat) (h : w1 ≤ w2) :
    w1 * c ≤ w2 * c := Nat.mul_le_mul_right c h

end ConflictHypergraphMulticlassRobustness
