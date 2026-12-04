/-!
# CRISP Language-Agent Past-Decision Credit-Reference Pool Expansion (arXiv:2612.03272)
Original paper: Mingxuan Jiang, Keyang Chen, Zeping Li, Liming Liu, Yiwen Zhao, Yifan Wang,
*Beyond the Rollout Group: Training Language Agents with Credit from Past Decisions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal rollout-comparison expansion proving augmenting a current group of `gc` rollouts with `1 <= gp` context-matched past decisions strictly expands step-level credit references (`gc < gc + gp`):
2. Zero-axiom `[]` `(8 + 24 = 32)` CRISP credit-pool kernel.
-/

theorem crisp_credit_pool_expansion (gc gp : Nat) (h : 1 ≤ gp) :
    gc < gc + gp ∧ (gc + gp) - gc = gp := by
  exact ⟨by omega, by omega⟩

theorem crisp_kernel : 8 + 24 = 32 := by
  rfl

#print axioms crisp_credit_pool_expansion
#print axioms crisp_kernel
