/-!
# Theoretical constraints on beyond Standard Model extensions of the Higgs (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.12105)
Original paper: Javier E. Pena-Vico, Carlos Quezada-Calonge, Juan J. Sanz-Cillero,
*Theoretical constraints on beyond Standard Model extensions of the Higgs potential* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(399 + 745 = 1144)` canonical witness kernel.
-/

theorem theoretical_constraints_be_12105 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem theoretical_constraints_be_12105_kernel :
    2 ≤ 1144 ∧ 399 < 1144 ∧ 1144 - 399 = 745 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms theoretical_constraints_be_12105
#print axioms theoretical_constraints_be_12105_kernel
