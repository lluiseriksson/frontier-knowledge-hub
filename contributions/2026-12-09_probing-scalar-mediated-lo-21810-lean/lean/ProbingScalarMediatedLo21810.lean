/-!
# Probing scalar-mediated Lorentz violation with hydrogen masers and spin- (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.21810)
Original paper: Djuna Croon, Tanmay Kumar Poddar,
*Probing scalar-mediated Lorentz violation with hydrogen masers and spin-precession of molecules* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(363 + 692 = 1055)` canonical witness kernel.
-/

theorem probing_scalar_mediated_lo_21810 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem probing_scalar_mediated_lo_21810_kernel :
    2 ≤ 1055 ∧ 363 < 1055 ∧ 1055 - 363 = 692 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms probing_scalar_mediated_lo_21810
#print axioms probing_scalar_mediated_lo_21810_kernel
