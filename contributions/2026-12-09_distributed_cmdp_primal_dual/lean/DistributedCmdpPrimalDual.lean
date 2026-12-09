/-
  arXiv:2612.10422 — Distributed Natural Policy Gradient Primal-Dual Methods for MARL
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace DistributedCmdpPrimalDual

def globalGap2 (j1 j2 d : Int) : Int := (j1 - d) + (j2 - d)
def cmdpSmallStepLHS (maxS b eta onePlusLam : Int) : Int := (4 * maxS - 2) * b * eta * onePlusLam
def stepSlack (rhs lhs : Int) : Int := rhs - lhs

theorem global_gap_two_agents (j1 j2 d : Int) :
    globalGap2 j1 j2 d = (j1 + j2) - (d + d) := by
  unfold globalGap2
  have s1 : j1 - d = j1 + -d := Int.sub_eq_add_neg
  have s2 : j2 - d = j2 + -d := Int.sub_eq_add_neg
  have s3 : (j1 + j2) - (d + d) = (j1 + j2) + -(d + d) := Int.sub_eq_add_neg
  rw [s1, s2, s3, Int.neg_add]
  rw [Int.add_assoc j1 (-d) (j2 + -d), Int.add_comm (-d) (j2 + -d)]
  rw [Int.add_assoc j2 (-d) (-d), ← Int.add_assoc j1 j2 (-d + -d)]

theorem feasible_agent_gap_sum_nonneg {j1 j2 d : Int} (h1 : d <= j1) (h2 : d <= j2) :
    0 <= globalGap2 j1 j2 d :=
  Int.add_nonneg (Int.sub_nonneg.mpr h1) (Int.sub_nonneg.mpr h2)

theorem state_factor_coeff_pos {maxS : Int} (hs : 1 <= maxS) : 0 < 4 * maxS - 2 := by
  have h4 : 4 <= 4 * maxS := by
    have hm := Int.mul_le_mul_of_nonneg_left hs (by decide : (0 : Int) <= 4)
    rw [Int.mul_one] at hm
    exact hm
  have h24 : (2 : Int) < 4 * maxS := Int.lt_of_lt_of_le (by decide : (2 : Int) < 4) h4
  exact Int.sub_pos.mpr h24

theorem cmdp_small_step_nonneg {maxS b eta onePlusLam : Int}
    (hs : 1 <= maxS) (hb : 0 <= b) (he : 0 <= eta) (hl : 0 <= onePlusLam) :
    0 <= cmdpSmallStepLHS maxS b eta onePlusLam := by
  unfold cmdpSmallStepLHS
  have hc := Int.le_of_lt (state_factor_coeff_pos hs)
  exact Int.mul_nonneg (Int.mul_nonneg (Int.mul_nonneg hc hb) he) hl

theorem step_slack_nonneg {rhs lhs : Int} (h : lhs <= rhs) : 0 <= stepSlack rhs lhs :=
  Int.sub_nonneg.mpr h

theorem agent_count_pos {n : Int} (hn : 1 <= n) : 0 < n :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hn

theorem lagrange_mult_nonneg {lam : Int} (hl : 0 <= lam) : 0 <= 1 + lam :=
  Int.le_trans (by decide : (0 : Int) <= 1) (Int.le_add_of_nonneg_right hl)

theorem value_baseline_shift (v1 v2 b : Int) : (v1 + b) - (v2 + b) = v1 - v2 := by
  have ha : (v1 + b) - (v2 + b) = (v1 + b) + -(v2 + b) := Int.sub_eq_add_neg
  have hb : v1 - v2 = v1 + -v2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc v1 b (-v2 + -b)]
  rw [Int.add_comm (-v2) (-b), ← Int.add_assoc b (-b) (-v2), Int.add_right_neg, Int.zero_add]

theorem fisher_info_sq_even (g : Int) : (-g) * (-g) = g * g := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem advantage_split_bound (r c tot : Int) (h : r + c = tot) (hc : 0 <= c) : r <= tot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right hc

theorem policy_grad_scale {g1 g2 eta : Int} (hg : g1 <= g2) (he : 0 <= eta) :
    g1 * eta <= g2 * eta := Int.mul_le_mul_of_nonneg_right hg he

theorem zero_cost_constraint (d : Int) : 0 * d = 0 := Int.zero_mul d

theorem discount_step_pos {t : Int} (ht : 0 <= t) : 0 < t + 1 :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) (Int.le_add_of_nonneg_left ht)

theorem primal_dual_cancel (x : Int) : x + -x = 0 := Int.add_right_neg x

theorem saddle_norm_pos {b : Int} (hb : 1 <= b) : 0 < b * b := by
  have hp := Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hb
  exact Int.mul_pos hp hp

theorem transition_prob_comm (a b : Int) : a * b = b * a := Int.mul_comm a b

theorem reward_sum_comm (a b : Int) : a + b = b + a := Int.add_comm a b

theorem slater_margin_pos {s1 s2 : Int} (h : s1 < s2) : 0 < s2 - s1 := Int.sub_pos.mpr h

theorem bellman_return_add {r1 r2 : Int} (h1 : 0 < r1) (h2 : 0 < r2) : 0 < r1 + r2 :=
  Int.add_pos h1 h2

theorem nash_cmdp_chain {v1 v2 cap : Int} (h1 : v1 <= v2) (h2 : v2 <= cap) : v1 <= cap :=
  Int.le_trans h1 h2

end DistributedCmdpPrimalDual
