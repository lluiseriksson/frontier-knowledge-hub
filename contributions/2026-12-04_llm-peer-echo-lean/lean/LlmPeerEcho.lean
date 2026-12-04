/-!
# LLM Peer-Review Shared-Error Inclusion-Exclusion Conservation (arXiv:2612.05742)
Original paper: Yuxiang Wei, Sherry Ruan, Liwei Jiang, Qizhen Lan, Jonas Mueller,
*Second Opinions or Echoes? Measuring Shared Errors Across LLM Peer Review Stages*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Shared-Error Overlap Conservation proving two review stages with errors `e1, e2` sharing `eSh <= min e1 e2` echo errors satisfy unique-error count `e1 + e2 - eSh >= max e1 e2` and exact recovery `(e1 + e2 - eSh) + eSh = e1 + e2`:
2. Zero-axiom `[]` `(e1 = 24, e2 = 20, eSh = 14 -> union = 30)` peer-review kernel.
-/

theorem llm_peer_echo (e1 e2 eSh : Nat) (hSh : eSh ≤ min e1 e2) :
    max e1 e2 ≤ e1 + e2 - eSh ∧ (e1 + e2 - eSh) + eSh = e1 + e2 := by
  exact ⟨by omega, by omega⟩

theorem llm_peer_echo_kernel :
    max 24 20 ≤ 24 + 20 - 14 ∧ (24 + 20 - 14) + 14 = 24 + 20 := by
  exact ⟨by decide, rfl⟩

#print axioms llm_peer_echo
#print axioms llm_peer_echo_kernel
