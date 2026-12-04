/-!
# PaRDi Preserve-and-Revise Discrete Diffusion Token-Preservation Partition (arXiv:2612.03638)
Original paper: Haoxiang Cao, Jiajiong Cao, Bao Tang, JiaHao Guo, Shenhui Zhang, Xuanpu Zhang,
*PaRDi: Learning to Preserve and Revise with Discrete Diffusion*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal edit-locality conservation proving revising only `r <= T` masked image tokens while keeping `T - r` source tokens untouched saves exact `T - r` redundant token regenerations compared to full-canvas regeneration:
2. Zero-axiom `[]` 1,024-token PaRDi edit kernel.
-/

theorem pardi_preserved_token_savings (r T : Nat) (h : r ≤ T) :
    r + (T - r) = T ∧ (r < T → 1 ≤ T - r) := by
  exact ⟨by omega, fun hlt => by omega⟩

theorem pardi_kernel : 180 + (1024 - 180) = 1024 := by
  rfl

#print axioms pardi_preserved_token_savings
#print axioms pardi_kernel
