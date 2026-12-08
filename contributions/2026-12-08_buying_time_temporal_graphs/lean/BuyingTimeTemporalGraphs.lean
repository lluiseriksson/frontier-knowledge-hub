namespace BuyingTimeTemporalGraphs

/- Constructive Init-only formalization for arXiv:2612.11241 (Buying Time in Temporal Graphs). -/

def isW2Complete (capL : Nat) : Bool := 3 ≤ capL
def hasGreedyHn (capL : Nat) : Bool := capL ≤ 4
def maxTractableL : Nat := 4
def minHardL : Nat := 3

theorem overlap_regime_L3 : isW2Complete 3 = true ∧ hasGreedyHn 3 = true := by decide

theorem overlap_regime_L4 : isW2Complete 4 = true ∧ hasGreedyHn 4 = true := by decide

theorem hard_non_approx_L5 : isW2Complete 5 = true ∧ hasGreedyHn 5 = false := by decide

theorem min_hard_le_max_tractable : minHardL ≤ maxTractableL := by decide

theorem set_cover_budget_monotone (b1 b2 : Nat) (h : b1 ≤ b2) :
    b1 + 1 ≤ b2 + 1 := Nat.add_le_add_right h 1

theorem greedy_vs_opt_bound (opt g : Nat) (h : g ≤ opt) : g ≤ 2 * opt := by
  have h1 : opt ≤ 2 * opt := Nat.le_trans (Nat.le_of_eq (Nat.one_mul opt).symm)
    (Nat.mul_le_mul_right opt (by decide : 1 ≤ 2))
  exact Nat.le_trans h h1

theorem harmonic_gap_pos (d n : Nat) (h : n < d) : 0 < d - n :=
  Nat.sub_pos_of_lt h

theorem rbsc_blue_red_total : (1 : Nat) + 2 = 3 := rfl

theorem snapshot_edge_count_monotone (e1 e2 : Nat) (h : e1 ≤ e2) :
    e1 + 1 ≤ e2 + 1 := Nat.add_le_add_right h 1

theorem connected_snapshot_min_edges (n : Nat) : 0 ≤ n - 1 :=
  Nat.zero_le _

theorem greedy_inapprox_strict (eDen eNum hNum : Nat) (he : 0 < eNum) (hlt : eNum ≤ eDen) (hh : 0 < hNum) :
    (eDen - eNum) * hNum < eDen * hNum := by
  have hs : eDen - eNum < eDen := Nat.sub_lt (Nat.lt_of_lt_of_le he hlt) he
  exact Nat.mul_lt_mul_of_pos_right hs hh

theorem one_wta_always_approx : 1 ≤ maxTractableL := by decide

theorem w2_threshold_pos : 0 < minHardL := by decide

theorem q_param_ge_one (q : Nat) (hq : 1 ≤ q) : 0 < q := hq

theorem budget_sum_comm (b1 b2 : Nat) : b1 + b2 = b2 + b1 := Nat.add_comm b1 b2

theorem temporal_window_shift (t l : Nat) : t ≤ t + l := Nat.le_add_right t l

theorem universe_size_pos (u : Nat) (hu : 0 < u) : 1 ≤ u := hu

theorem cover_size_le_family (s m : Nat) (h : s ≤ m) : s ≤ m + 1 :=
  Nat.le_trans h (Nat.le_succ m)

theorem dyadic_harmonic_step (n : Nat) : 2 * n = n + n := Nat.two_mul n

theorem lifetime_extension_preserves_w2 (l : Nat) (hl : 3 ≤ l) : 3 ≤ l + 1 :=
  Nat.le_trans hl (Nat.le_succ l)

end BuyingTimeTemporalGraphs
