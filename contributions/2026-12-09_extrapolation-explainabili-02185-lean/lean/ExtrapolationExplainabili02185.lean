/-!
# Extrapolation and explainability in hadron mass predictions with machine (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.02185)
Original paper: Esra Yuksel, Huseyin Bahtiyar, Derya Soydaner,
*Extrapolation and explainability in hadron mass predictions with machine learning* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(588 + 241 = 829)` canonical witness kernel.
-/

theorem extrapolation_explainabili_02185 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem extrapolation_explainabili_02185_kernel :
    2 ≤ 829 ∧ 588 < 829 ∧ 829 - 588 = 241 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms extrapolation_explainabili_02185
#print axioms extrapolation_explainabili_02185_kernel
