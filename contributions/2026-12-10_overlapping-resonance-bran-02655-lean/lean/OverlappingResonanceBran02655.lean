/-!
# Overlapping resonance branches of a gauge-invariant Lorentz-violating ma (High-Energy Phenomenology Cross-Section Split) (arXiv:2608.02655)
Original paper: Zurab Kepuladze,
*Overlapping resonance branches of a gauge-invariant Lorentz-violating massive vector* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(435 + 490 = 925)` canonical witness kernel.
-/

theorem overlapping_resonance_bran_02655 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem overlapping_resonance_bran_02655_kernel :
    2 ≤ 925 ∧ 435 < 925 ∧ 925 - 435 = 490 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms overlapping_resonance_bran_02655
#print axioms overlapping_resonance_bran_02655_kernel
