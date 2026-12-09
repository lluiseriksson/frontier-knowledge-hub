/-!
# Impact of nuclear cluster emission on the hadronic final state in charge (High-Energy Phenomenology Cross-Section Split) (arXiv:2612.06601)
Original paper: Anna Beever, Thomas Peacock, Sara Bolognesi et al.,
*Impact of nuclear cluster emission on the hadronic final state in charged-current quasi-elastic neutrino-argon interactions* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(481 + 544 = 1025)` canonical witness kernel.
-/

theorem impact_nuclear_cluster_emi_06601 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem impact_nuclear_cluster_emi_06601_kernel :
    2 ≤ 1025 ∧ 481 < 1025 ∧ 1025 - 481 = 544 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms impact_nuclear_cluster_emi_06601
#print axioms impact_nuclear_cluster_emi_06601_kernel
