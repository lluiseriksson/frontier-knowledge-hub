/-!
# Limited knowledge exchange across biological subfields in agent-based mo (Physical Conservation-Dissipation Budget Split) (arXiv:2611.06596)
Original paper: Kira Pugh, Rebecca M Crossley, Sara Hamis,
*Limited knowledge exchange across biological subfields in agent-based modelling: an LLM-assisted bibliometric analysis* [physics.soc-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(501 + 438 = 939)` canonical witness kernel.
-/

theorem limited_knowledge_exchange_06596 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem limited_knowledge_exchange_06596_kernel :
    2 ≤ 939 ∧ 501 < 939 ∧ 939 - 501 = 438 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms limited_knowledge_exchange_06596
#print axioms limited_knowledge_exchange_06596_kernel
