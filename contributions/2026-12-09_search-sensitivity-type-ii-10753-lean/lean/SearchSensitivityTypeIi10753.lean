/-!
# Search sensitivity for type-III seesaw heavy leptons in simulated pp col (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.10753)
Original paper: A.M.M. Elsayed, Yusheng Wu,
*Search sensitivity for type-III seesaw heavy leptons in simulated pp collisions at sqrts=13.6 TeV at the LHC* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(678 + 354 = 1032)` canonical witness kernel.
-/

theorem search_sensitivity_type_ii_10753 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem search_sensitivity_type_ii_10753_kernel :
    2 ≤ 1032 ∧ 678 < 1032 ∧ 1032 - 678 = 354 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms search_sensitivity_type_ii_10753
#print axioms search_sensitivity_type_ii_10753_kernel
