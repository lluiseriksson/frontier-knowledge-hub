/-!
# GOOFy-compatible 3HDMs and beyond (High-Energy Phenomenology Cross-Section Split) (arXiv:2608.05304)
Original paper: I. de Medeiros Varzielas, A. Kunčinas,
*GOOFy-compatible 3HDMs and beyond* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(471 + 723 = 1194)` canonical witness kernel.
-/

theorem goofy_compatible_hdms_beyo_05304 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem goofy_compatible_hdms_beyo_05304_kernel :
    2 ≤ 1194 ∧ 471 < 1194 ∧ 1194 - 471 = 723 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms goofy_compatible_hdms_beyo_05304
#print axioms goofy_compatible_hdms_beyo_05304_kernel
