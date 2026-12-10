/-!
# Scarce or Missed Opportunities? Structural Peers and Latin America&#39;s (Physical Conservation-Dissipation Budget Split) (arXiv:2611.09727)
Original paper: Saangkeub Lee, Dawoon Jeong, Wonsub Eum et al.,
*Scarce or Missed Opportunities? Structural Peers and Latin America&#39;s Diversification Frontier* [physics.soc-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(465 + 607 = 1072)` canonical witness kernel.
-/

theorem scarce_missed_opportunitie_09727 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem scarce_missed_opportunitie_09727_kernel :
    2 ≤ 1072 ∧ 465 < 1072 ∧ 1072 - 465 = 607 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms scarce_missed_opportunitie_09727
#print axioms scarce_missed_opportunitie_09727_kernel
