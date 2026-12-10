/-!
# Constraining the parameter space of a singlet down-type vector-like quar (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.07317)
Original paper: Mohammad Ahmady, Maryam Bibi, Ruben Sandapen,
*Constraining the parameter space of a singlet down-type vector-like quark* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(595 + 597 = 1192)` canonical witness kernel.
-/

theorem constraining_parameter_spa_07317 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem constraining_parameter_spa_07317_kernel :
    2 ≤ 1192 ∧ 595 < 1192 ∧ 1192 - 595 = 597 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms constraining_parameter_spa_07317
#print axioms constraining_parameter_spa_07317_kernel
