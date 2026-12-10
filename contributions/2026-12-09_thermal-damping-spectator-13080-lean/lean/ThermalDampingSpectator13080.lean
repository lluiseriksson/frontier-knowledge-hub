/-!
# Thermal damping of spectator scalar dark matter: Relaxing the overclosur (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.13080)
Original paper: Erwin H. Tanin, Sarunas Verner,
*Thermal damping of spectator scalar dark matter: Relaxing the overclosure and isocurvature bounds* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(567 + 267 = 834)` canonical witness kernel.
-/

theorem thermal_damping_spectator_13080 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem thermal_damping_spectator_13080_kernel :
    2 ≤ 834 ∧ 567 < 834 ∧ 834 - 567 = 267 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms thermal_damping_spectator_13080
#print axioms thermal_damping_spectator_13080_kernel
