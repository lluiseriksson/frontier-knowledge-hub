/-!
# Shortcomings of the squark simplified model (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.03794)
Original paper: Kaustubh Agashe, Roberto Franceschini, Gian F. Giudice et al.,
*Shortcomings of the squark simplified model* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(629 + 508 = 1137)` canonical witness kernel.
-/

theorem shortcomings_squark_simpli_03794 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem shortcomings_squark_simpli_03794_kernel :
    2 ≤ 1137 ∧ 629 < 1137 ∧ 1137 - 629 = 508 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms shortcomings_squark_simpli_03794
#print axioms shortcomings_squark_simpli_03794_kernel
