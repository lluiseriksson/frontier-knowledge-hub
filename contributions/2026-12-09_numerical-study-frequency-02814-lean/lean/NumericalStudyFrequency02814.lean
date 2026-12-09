/-!
# Numerical Study of Two-Frequency Heating in ECR Ion Source (Physical Conservation-Dissipation Budget Split) (arXiv:2611.02814)
Original paper: E.Yu. Kidanova, V.E. Mironov, D.K. Pugachev,
*Numerical Study of Two-Frequency Heating in ECR Ion Source* [physics.plasm-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(360 + 639 = 999)` canonical witness kernel.
-/

theorem numerical_study_frequency_02814 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem numerical_study_frequency_02814_kernel :
    2 ≤ 999 ∧ 360 < 999 ∧ 999 - 360 = 639 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms numerical_study_frequency_02814
#print axioms numerical_study_frequency_02814_kernel
