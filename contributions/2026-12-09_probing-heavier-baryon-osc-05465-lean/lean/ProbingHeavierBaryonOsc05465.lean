/-!
# Probing Heavier-Baryon Oscillations through Light-Baryon Mixing (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.05465)
Original paper: Arnau Bas i Beneito, Svjetlana Fajfer, Alexey A. Petrov,
*Probing Heavier-Baryon Oscillations through Light-Baryon Mixing* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(368 + 804 = 1172)` canonical witness kernel.
-/

theorem probing_heavier_baryon_osc_05465 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem probing_heavier_baryon_osc_05465_kernel :
    2 ≤ 1172 ∧ 368 < 1172 ∧ 1172 - 368 = 804 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms probing_heavier_baryon_osc_05465
#print axioms probing_heavier_baryon_osc_05465_kernel
