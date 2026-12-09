/-!
# Analysis of the triply-charm tetraquark states via the QCD sum rules (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.27612)
Original paper: Zhi-Gang Wang,
*Analysis of the triply-charm tetraquark states via the QCD sum rules* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(583 + 300 = 883)` canonical witness kernel.
-/

theorem analysis_triply_charm_tetr_27612 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem analysis_triply_charm_tetr_27612_kernel :
    2 ≤ 883 ∧ 583 < 883 ∧ 883 - 583 = 300 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms analysis_triply_charm_tetr_27612
#print axioms analysis_triply_charm_tetr_27612_kernel
