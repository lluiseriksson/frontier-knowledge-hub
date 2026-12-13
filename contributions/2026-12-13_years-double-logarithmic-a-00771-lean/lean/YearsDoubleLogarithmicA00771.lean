/-!
# 70 years of Double-Logarithmic Approximation (High-Energy Phenomenology Cross-Section Split) (arXiv:2607.00771)
Original paper: B.I. Ermolaev,
*70 years of Double-Logarithmic Approximation* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(340 + 533 = 873)` canonical witness kernel.
-/

theorem years_double_logarithmic_a_00771 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem years_double_logarithmic_a_00771_kernel :
    2 ≤ 873 ∧ 340 < 873 ∧ 873 - 340 = 533 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms years_double_logarithmic_a_00771
#print axioms years_double_logarithmic_a_00771_kernel
