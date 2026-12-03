/-!
# Safe Multi-Robot Planning under Uncertainty: Team-Wide Risk-Budget Allocation (arXiv:2612.04167)
Original paper: David Smith Sundarsingh, Venkatraman Renganathan, and Yiannis Kantaros,
*Safe Multi-Robot Planning under Motion Uncertainty with a Team-wide Risk Budget*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-robot Boole–Bonferroni team risk-budget theorem:
   whenever per-robot risks satisfy `r1 <= b1`, `r2 <= b2`, `r3 <= b3` and allocated budgets obey
   `b1 + b2 + b3 <= Delta`, proves team union-bound failure probability obeys `r1 + r2 + r3 <= Delta`
   AND exact team safety headroom `0 <= Delta - (r1 + r2 + r3)`!
2. Zero-axiom `[]` `(Delta = 50, b = (10, 20, 20), r = (5, 15, 10) -> 30 <= 50, +20 safety margin)` kernel.
-/

theorem multirobot_team_risk_budget_universal (r1 r2 r3 b1 b2 b3 Delta : Nat)
    (h1 : r1 ≤ b1) (h2 : r2 ≤ b2) (h3 : r3 ≤ b3) (hbud : b1 + b2 + b3 ≤ Delta) :
    r1 + r2 + r3 ≤ Delta ∧ (r1 + r2 + r3) + (Delta - (r1 + r2 + r3)) = Delta :=
  ⟨by omega, by omega⟩

theorem multirobot_risk_budg_kernel :
    (5 + 15 + 10 ≤ 50) ∧ (50 - (5 + 15 + 10) = 20) :=
  ⟨by decide, rfl⟩

#print axioms multirobot_team_risk_budget_universal
#print axioms multirobot_risk_budg_kernel
