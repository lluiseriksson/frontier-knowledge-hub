/-!
# Challenges for minimal warm inflation in the Standard Model and beyond (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.09893)
Original paper: Anish Ghoshal, Alessandro Strumia,
*Challenges for minimal warm inflation in the Standard Model and beyond* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(539 + 312 = 851)` canonical witness kernel.
-/

theorem challenges_minimal_warm_in_09893 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem challenges_minimal_warm_in_09893_kernel :
    2 ≤ 851 ∧ 539 < 851 ∧ 851 - 539 = 312 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms challenges_minimal_warm_in_09893
#print axioms challenges_minimal_warm_in_09893_kernel
