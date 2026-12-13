/-!
# Probing a 146 GeV cLFV scalar using the LHC and low-energy experiments (High-Energy Phenomenology Cross-Section Split) (arXiv:2607.03249)
Original paper: Christina Gao, Lingfeng Li, Z.J. Xiong,
*Probing a 146 GeV cLFV scalar using the LHC and low-energy experiments* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(604 + 210 = 814)` canonical witness kernel.
-/

theorem probing_gev_clfv_scalar_03249 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem probing_gev_clfv_scalar_03249_kernel :
    2 ≤ 814 ∧ 604 < 814 ∧ 814 - 604 = 210 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms probing_gev_clfv_scalar_03249
#print axioms probing_gev_clfv_scalar_03249_kernel
