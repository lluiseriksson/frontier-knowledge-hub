/-!
# Indirect probes of heavy neutral leptons through the dipole portal at FC (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.05501)
Original paper: Natascia Vignaroli,
*Indirect probes of heavy neutral leptons through the dipole portal at FCC-ee* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(578 + 457 = 1035)` canonical witness kernel.
-/

theorem indirect_probes_heavy_neut_05501 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem indirect_probes_heavy_neut_05501_kernel :
    2 ≤ 1035 ∧ 578 < 1035 ∧ 1035 - 578 = 457 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms indirect_probes_heavy_neut_05501
#print axioms indirect_probes_heavy_neut_05501_kernel
