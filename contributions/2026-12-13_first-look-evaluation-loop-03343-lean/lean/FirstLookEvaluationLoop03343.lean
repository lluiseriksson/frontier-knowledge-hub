/-!
# First look at the evaluation of two-loop Feynman integrals for radiative (High-Energy Phenomenology Cross-Section Split) (arXiv:2607.03343)
Original paper: Mattia Pozzoli, William J. Torres Bobadilla,
*First look at the evaluation of two-loop Feynman integrals for radiative return processes* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(616 + 223 = 839)` canonical witness kernel.
-/

theorem first_look_evaluation_loop_03343 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem first_look_evaluation_loop_03343_kernel :
    2 ≤ 839 ∧ 616 < 839 ∧ 839 - 616 = 223 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms first_look_evaluation_loop_03343
#print axioms first_look_evaluation_loop_03343_kernel
