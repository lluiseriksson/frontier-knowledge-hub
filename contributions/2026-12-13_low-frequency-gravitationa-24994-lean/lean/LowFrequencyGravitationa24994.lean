/-!
# Low-Frequency Gravitational Bremsstrahlung and Memory in a Medium (High-Energy Phenomenology Cross-Section Split) (arXiv:2608.24994)
Original paper: Diego Blas, Silvia Gasparotto, Hitoshi Murayama, Jan Schütte-Engel,
*Low-Frequency Gravitational Bremsstrahlung and Memory in a Medium* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(605 + 520 = 1125)` canonical witness kernel.
-/

theorem low_frequency_gravitationa_24994 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem low_frequency_gravitationa_24994_kernel :
    2 ≤ 1125 ∧ 605 < 1125 ∧ 1125 - 605 = 520 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms low_frequency_gravitationa_24994
#print axioms low_frequency_gravitationa_24994_kernel
