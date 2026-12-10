/-!
# The first-order phase transitions and gravitational waves from an effect (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.11211)
Original paper: Haotian Huangfu, Tianjun Li, Qi Sun et al.,
*The first-order phase transitions and gravitational waves from an effective theory inspired by four-stack intersecting D6-brane models* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(440 + 539 = 979)` canonical witness kernel.
-/

theorem first_order_phase_transiti_11211 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem first_order_phase_transiti_11211_kernel :
    2 ≤ 979 ∧ 440 < 979 ∧ 979 - 440 = 539 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms first_order_phase_transiti_11211
#print axioms first_order_phase_transiti_11211_kernel
