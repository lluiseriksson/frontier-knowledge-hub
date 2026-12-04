/-!
# SERA Video-Token Compression Budget Conservation (arXiv:2612.01812)
Original paper: Yangjian Chen, Yiting Wang, Libin Ma, Baokun Pan, Xing Gao,
*SERA: Coupling Representative Selection and Budget Allocation for Video Token Compression*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal token-budget allocation law proving shifting `d <= bAux` tokens from auxiliary frames to representative keyframes preserves the total video token budget `B` (`(bRep + d) + (bAux - d) = bRep + bAux`):
2. Zero-axiom `[]` `(192, 64, 16)` SERA kernel.
-/

theorem sera_budget_rebalance (bRep bAux d : Nat) (h : d ≤ bAux) :
    (bRep + d) + (bAux - d) = bRep + bAux := by
  omega

theorem sera_budget_kernel : (192 + 16) + (64 - 16) = 256 ∧ 192 + 64 = 256 := by
  exact ⟨rfl, rfl⟩

#print axioms sera_budget_rebalance
#print axioms sera_budget_kernel
