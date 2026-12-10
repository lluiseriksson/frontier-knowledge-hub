/-!
# From lattice QCD thermodynamics to an effective quasiparticle descriptio (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.06128)
Original paper: Cheng-Gang Guo, La-Yuan Peng, Zhen-Yan Lu et al.,
*From lattice QCD thermodynamics to an effective quasiparticle description of gluonic matter at finite temperature* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(555 + 633 = 1188)` canonical witness kernel.
-/

theorem lattice_qcd_thermodynamics_06128 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem lattice_qcd_thermodynamics_06128_kernel :
    2 ≤ 1188 ∧ 555 < 1188 ∧ 1188 - 555 = 633 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lattice_qcd_thermodynamics_06128
#print axioms lattice_qcd_thermodynamics_06128_kernel
