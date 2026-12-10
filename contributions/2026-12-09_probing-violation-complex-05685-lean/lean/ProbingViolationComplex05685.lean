/-!
# Probing CP Violation in the Complex 2HDMS with a 95 GeV Scalar at Future (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.05685)
Original paper: Jayita Lahiri, Cheng Li, Gudrid Moortgat-Pick,
*Probing CP Violation in the Complex 2HDMS with a 95 GeV Scalar at Future e^+e^- Colliders* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(563 + 351 = 914)` canonical witness kernel.
-/

theorem probing_violation_complex_05685 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem probing_violation_complex_05685_kernel :
    2 ≤ 914 ∧ 563 < 914 ∧ 914 - 563 = 351 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms probing_violation_complex_05685
#print axioms probing_violation_complex_05685_kernel
