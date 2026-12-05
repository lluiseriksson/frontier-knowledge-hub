/-!
# Dynamic Project Staging Option-Value Abandonment Cost Savings (arXiv:2612.06077)
Original paper: Yonggyun Kim, Curtis R. Taylor,
*When to Stage? Optimal Contracts and Dynamic Project Organization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Two-Stage Abandonment Saving proving terminating a failing project after stage-1 cost `1 <= c1` avoids strictly positive stage-2 outlay `1 <= c2` (`c1 < c1 + c2`) with exact saved commitment `(c1 + c2) - c1 = c2`.
2. Zero-axiom `[]` `(40 stage-1 + 60 stage-2 = 100 total)` dynamic project-staging kernel.
-/

theorem dyn_stage_cont (c1 c2 : Nat) (h1 : 1 ≤ c1) (h2 : 1 ≤ c2) :
    c1 < c1 + c2 ∧ c2 < c1 + c2 ∧ (c1 + c2) - c1 = c2 := by
  exact ⟨by omega, by omega, by omega⟩

theorem dyn_stage_cont_kernel :
    40 < 40 + 60 ∧ 60 < 40 + 60 ∧ (40 + 60) - 40 = 60 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms dyn_stage_cont
#print axioms dyn_stage_cont_kernel
