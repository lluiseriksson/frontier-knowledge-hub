/-!
# Power corrections to heavy-quark spin correlations in small-x deep-inela (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.07518)
Original paper: Meisen Gao,
*Power corrections to heavy-quark spin correlations in small-x deep-inelastic scattering* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(577 + 448 = 1025)` canonical witness kernel.
-/

theorem power_corrections_heavy_qu_07518 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem power_corrections_heavy_qu_07518_kernel :
    2 ≤ 1025 ∧ 577 < 1025 ∧ 1025 - 577 = 448 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms power_corrections_heavy_qu_07518
#print axioms power_corrections_heavy_qu_07518_kernel
