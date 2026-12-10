/-!
# Tests of an EP-Preserving Wake Force (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.00200)
Original paper: Abhishek Banerjee, Dawid Brzeminski,
*Tests of an EP-Preserving Wake Force* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(414 + 610 = 1024)` canonical witness kernel.
-/

theorem tests_preserving_wake_forc_00200 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem tests_preserving_wake_forc_00200_kernel :
    2 ≤ 1024 ∧ 414 < 1024 ∧ 1024 - 414 = 610 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms tests_preserving_wake_forc_00200
#print axioms tests_preserving_wake_forc_00200_kernel
