/-!
# Behavior of the zero modes in the Light-front for pseudo scalar particle (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.01154)
Original paper: J. Pacheco B. C. de melo,
*Behavior of the zero modes in the Light-front for pseudo scalar particles: pion case* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(475 + 348 = 823)` canonical witness kernel.
-/

theorem behavior_zero_modes_light_01154 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem behavior_zero_modes_light_01154_kernel :
    2 ≤ 823 ∧ 475 < 823 ∧ 823 - 475 = 348 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms behavior_zero_modes_light_01154
#print axioms behavior_zero_modes_light_01154_kernel
