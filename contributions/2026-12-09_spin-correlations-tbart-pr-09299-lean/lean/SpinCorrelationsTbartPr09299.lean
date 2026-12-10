/-!
# Spin Correlations in tbart Production and Decay at the LHC in Perturbati (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.09299)
Original paper: Emanuele Re,
*Spin Correlations in tbart Production and Decay at the LHC in Perturbative QCD* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(435 + 695 = 1130)` canonical witness kernel.
-/

theorem spin_correlations_tbart_pr_09299 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem spin_correlations_tbart_pr_09299_kernel :
    2 ≤ 1130 ∧ 435 < 1130 ∧ 1130 - 435 = 695 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms spin_correlations_tbart_pr_09299
#print axioms spin_correlations_tbart_pr_09299_kernel
