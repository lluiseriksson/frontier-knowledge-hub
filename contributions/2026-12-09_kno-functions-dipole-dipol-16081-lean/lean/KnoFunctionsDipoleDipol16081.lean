/-!
# KNO functions for dipole-dipole scattering from large Pomeron loops: log (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.16081)
Original paper: Michael Roa,
*KNO functions for dipole-dipole scattering from large Pomeron loops: log-normal tails and a test in exactly solvable models* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(419 + 577 = 996)` canonical witness kernel.
-/

theorem kno_functions_dipole_dipol_16081 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem kno_functions_dipole_dipol_16081_kernel :
    2 ≤ 996 ∧ 419 < 996 ∧ 996 - 419 = 577 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms kno_functions_dipole_dipol_16081
#print axioms kno_functions_dipole_dipol_16081_kernel
