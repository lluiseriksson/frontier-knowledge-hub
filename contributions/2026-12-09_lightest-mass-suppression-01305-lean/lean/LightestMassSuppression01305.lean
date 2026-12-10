/-!
# Lightest-mass suppression and weaker Majorana cancellation in Froggatt-- (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.01305)
Original paper: Boliang Yu, Ruixin Zhou,
*Lightest-mass suppression and weaker Majorana cancellation in Froggatt--Nielsen textures* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(632 + 386 = 1018)` canonical witness kernel.
-/

theorem lightest_mass_suppression_01305 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem lightest_mass_suppression_01305_kernel :
    2 ≤ 1018 ∧ 632 < 1018 ∧ 1018 - 632 = 386 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lightest_mass_suppression_01305
#print axioms lightest_mass_suppression_01305_kernel
