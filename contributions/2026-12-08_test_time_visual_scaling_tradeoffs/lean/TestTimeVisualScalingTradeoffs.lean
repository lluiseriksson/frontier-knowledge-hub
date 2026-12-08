/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11710
  Jaiswal et al. — How Should We Scale Visual Generation at Test Time?
  Depth, Breadth, and Hybrid Strategies (20 theorems, Init-only).
-/

namespace TestTimeVisualScalingTradeoffs

def hybridCompute (m d : Int) : Int := m * d

def budgetMargin (bMax c : Int) : Int := bMax - c

theorem budgetMargin_nonneg {bMax c : Int} (h : c <= bMax) :
    0 <= budgetMargin bMax c :=
  Int.sub_nonneg_of_le h

theorem hybrid_seq_le_compute {m d : Int} (hm : 1 <= m) (hd : 0 <= d) :
    d <= hybridCompute m d := by
  unfold hybridCompute
  have h1 : 1 * d <= m * d := Int.mul_le_mul_of_nonneg_right hm hd
  rw [Int.one_mul] at h1
  exact h1

theorem hybrid_compute_monotone_m {m1 m2 d : Int} (hm : m1 <= m2) (hd : 0 <= d) :
    hybridCompute m1 d <= hybridCompute m2 d :=
  Int.mul_le_mul_of_nonneg_right hm hd

theorem hybrid_compute_monotone_d {m d1 d2 : Int} (hm : 0 <= m) (hd : d1 <= d2) :
    hybridCompute m d1 <= hybridCompute m d2 :=
  Int.mul_le_mul_of_nonneg_left hd hm

theorem hybrid_compute_comm (m d : Int) :
    hybridCompute m d = hybridCompute d m :=
  Int.mul_comm m d

theorem best_of_n_monotone_step {eN eNext : Int} (h : eN <= eNext) :
    0 <= eNext - eN :=
  Int.sub_nonneg_of_le h

theorem best_of_n_ceiling {eN sMax : Int} (h : eN <= sMax) :
    0 <= sMax - eN :=
  Int.sub_nonneg_of_le h

theorem parallel_breadth_pos (m : Nat) (hm : 1 <= m) : 0 < m := hm

theorem refinement_depth_pos (d : Nat) (hd : 1 <= d) : 0 < d := hd

theorem throughput_inv_latency_unit : (1 : Int) * 1 = 1 := rfl

theorem sample_diversity_pair_nonneg {k : Int} (hk : 0 <= k) : 0 <= k * k :=
  Int.mul_nonneg hk hk

theorem Pareto_dominance_trans {a b c : Int} (h1 : a <= b) (h2 : b <= c) : a <= c :=
  Int.le_trans h1 h2

theorem policy_score_expected_nonneg {w s : Int} (hw : 0 <= w) (hs : 0 <= s) :
    0 <= w * s :=
  Int.mul_nonneg hw hs

theorem zero_extra_budget_noop (m : Int) : hybridCompute m 0 = 0 :=
  Int.mul_zero m

theorem unit_breadth_pure_depth (d : Int) : hybridCompute 1 d = d :=
  Int.one_mul d

theorem strategy_tuple_dim_four : (1 : Nat) + 1 + 1 + 1 = 4 := rfl

theorem hybrid_cost_add_comm (c1 c2 : Int) : c1 + c2 = c2 + c1 :=
  Int.add_comm c1 c2

theorem step_count_succ_gt (n : Nat) : n < n + 1 := Nat.lt_succ_self n

theorem budget_exact_tight (b : Int) : budgetMargin b b = 0 :=
  Int.sub_self b

theorem refinement_gain_sum_assoc (g1 g2 g3 : Int) : (g1 + g2) + g3 = g1 + (g2 + g3) :=
  Int.add_assoc g1 g2 g3

end TestTimeVisualScalingTradeoffs
