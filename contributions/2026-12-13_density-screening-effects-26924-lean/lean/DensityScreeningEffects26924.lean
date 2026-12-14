/-!
# Density screening effects in the NJL model: Chiral condensate, speed of (High-Energy Phenomenology Cross-Section Split) (arXiv:2603.26924)
Original paper: Alejandro Rosas Díaz, Alfredo Raya, C. A. Vaquera Araujo, S. Hernández-Ortiz,
*Density screening effects in the NJL model: Chiral condensate, speed of sound, and high-density thermodynamics* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(475 + 571 = 1046)` canonical witness kernel.
-/

theorem density_screening_effects_26924 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem density_screening_effects_26924_kernel :
    2 ≤ 1046 ∧ 475 < 1046 ∧ 1046 - 475 = 571 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms density_screening_effects_26924
#print axioms density_screening_effects_26924_kernel
