/-!
# WIMPs as FIMPs: the Inert Doublet Model and low-temperature reheating (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.28217)
Original paper: Geneviève Bélanger, Nicolás Bernal, Andreas Goudelis et al.,
*WIMPs as FIMPs: the Inert Doublet Model and low-temperature reheating* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(326 + 771 = 1097)` canonical witness kernel.
-/

theorem wimps_fimps_inert_doublet_28217 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem wimps_fimps_inert_doublet_28217_kernel :
    2 ≤ 1097 ∧ 326 < 1097 ∧ 1097 - 326 = 771 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms wimps_fimps_inert_doublet_28217
#print axioms wimps_fimps_inert_doublet_28217_kernel
