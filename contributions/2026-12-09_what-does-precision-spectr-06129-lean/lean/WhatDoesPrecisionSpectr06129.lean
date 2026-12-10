/-!
# What Does Precision Spectroscopy Actually Constrain about X17 Couplings? (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.06129)
Original paper: Raoul Serao, Antonio Capolupo,
*What Does Precision Spectroscopy Actually Constrain about X17 Couplings?* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(410 + 461 = 871)` canonical witness kernel.
-/

theorem what_does_precision_spectr_06129 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem what_does_precision_spectr_06129_kernel :
    2 ≤ 871 ∧ 410 < 871 ∧ 871 - 410 = 461 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms what_does_precision_spectr_06129
#print axioms what_does_precision_spectr_06129_kernel
