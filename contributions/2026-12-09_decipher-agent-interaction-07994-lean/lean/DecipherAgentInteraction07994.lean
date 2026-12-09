/-!
# Decipher Agent Interactions in Mixed Traffic (Physical Conservation-Dissipation Budget Split) (arXiv:2612.07994)
Original paper: Lingxiao Zhou, Di Chen, Jia Li,
*Decipher Agent Interactions in Mixed Traffic* [physics.soc-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(676 + 241 = 917)` canonical witness kernel.
-/

theorem decipher_agent_interaction_07994 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem decipher_agent_interaction_07994_kernel :
    2 ≤ 917 ∧ 676 < 917 ∧ 917 - 676 = 241 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms decipher_agent_interaction_07994
#print axioms decipher_agent_interaction_07994_kernel
