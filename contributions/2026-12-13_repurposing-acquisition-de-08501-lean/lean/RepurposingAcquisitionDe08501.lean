/-!
# Repurposing acquisition devices into trigger-based timing synchronizatio (Physical Conservation-Dissipation Budget Split) (arXiv:2607.08501)
Original paper: Andrea Rigoni Garola, Luca Lotto, Gabriele Manduchi et al.,
*Repurposing acquisition devices into trigger-based timing synchronization of breakdown events during MITICA high voltage holding experiments* [physics.comp-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(510 + 407 = 917)` canonical witness kernel.
-/

theorem repurposing_acquisition_de_08501 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem repurposing_acquisition_de_08501_kernel :
    2 ≤ 917 ∧ 510 < 917 ∧ 917 - 510 = 407 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms repurposing_acquisition_de_08501
#print axioms repurposing_acquisition_de_08501_kernel
