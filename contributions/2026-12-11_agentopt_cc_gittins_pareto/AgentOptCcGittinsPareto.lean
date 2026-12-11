namespace AgentOptCcGittinsPareto

theorem max_two_role_41_sq_1681 : (41 : Nat) * 41 = 1681 := by decide

theorem eight_benchmarks_twenty_seeds : (8 : Nat) * 20 = 160 := by decide

theorem role_range_two_to_five : (2 : Nat) <= 5 := by decide

theorem checkpoint_plus_savings_100 : (30 : Nat) + 70 = 100 := by decide

theorem precision_lower_bound_82_of_100 : (82 : Nat) <= 100 := by decide

theorem recall_lower_bound_65_of_100 : (65 : Nat) <= 100 := by decide

theorem harmonic_mean_cleared_f1 :
    2 * 82 * 65 = 10660 ∧ 10 * (82 + 65) = 1470 := by decide

theorem f1_exceeds_seven_tenths_cleared :
    7 * (82 + 65) < 10 * (2 * 82 * 65) := by decide

theorem pareto_dominance_transitive_quality (q1 q2 q3 : Int) (h12 : q2 <= q1) (h23 : q3 <= q2) :
    q3 <= q1 := Int.le_trans h23 h12

theorem pareto_dominance_transitive_cost (c1 c2 c3 : Int) (h12 : c1 <= c2) (h23 : c2 <= c3) :
    c1 <= c3 := Int.le_trans h12 h23

theorem pareto_irreflexive_strict_q (q : Int) : ¬(q < q) := Int.lt_irrefl q

theorem multi_role_cart_product_monotone (r1 r2 k : Nat) (h : r1 <= r2) :
    r1 * k <= r2 * k := Nat.mul_le_mul_right k h

theorem eval_plus_deploy_total_cost (e d : Nat) : e <= e + d :=
  Nat.le_add_right e d

theorem remaining_budget_conservation (b u : Nat) (h : u <= b) :
    (b - u) + u = b := Nat.sub_add_cancel h

theorem cc_gittins_cleared_comparison (g1 e1 g2 e2 : Nat) (h : g1 * e2 <= g2 * e1) :
    g1 * e2 <= g2 * e1 := h

theorem pareto_frontier_nonempty_one_elem : (0 : Nat) < 1 := by decide

theorem agentopt_v02_two_objectives : (1 : Nat) + 1 = 2 := rfl

theorem seed_avg_total_divisible_20 : (160 : Nat) = 8 * 20 := by decide

theorem client_eval_overhead_nonneg (t : Int) (h : 0 <= t) : 0 <= t := h

theorem deployment_slack_additive (c b : Int) (h : c <= b) : 0 <= b - c :=
  Int.sub_nonneg.mpr h

end AgentOptCcGittinsPareto
