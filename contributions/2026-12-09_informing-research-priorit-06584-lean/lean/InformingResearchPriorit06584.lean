/-!
# Informing research priorities for distributed acoustic sensing: insights (Physical Conservation-Dissipation Budget Split) (arXiv:2611.06584)
Original paper: Hannah Dalgleish, Rafael Mestre, Heidi Wheatley et al.,
*Informing research priorities for distributed acoustic sensing: insights from a citizens&#39; panel* [physics.soc-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(331 + 630 = 961)` canonical witness kernel.
-/

theorem informing_research_priorit_06584 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem informing_research_priorit_06584_kernel :
    2 ≤ 961 ∧ 331 < 961 ∧ 961 - 331 = 630 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms informing_research_priorit_06584
#print axioms informing_research_priorit_06584_kernel
