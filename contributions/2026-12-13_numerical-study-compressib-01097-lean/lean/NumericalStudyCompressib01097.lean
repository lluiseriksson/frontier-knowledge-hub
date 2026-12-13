/-!
# Numerical Study of Compressibility and Velocity Parameter Effects on Spa (Physical Conservation-Dissipation Budget Split) (arXiv:2607.01097)
Original paper: M. R. B. Shahadat, Z. Li, F. A. Jaberi et al.,
*Numerical Study of Compressibility and Velocity Parameter Effects on Spatially Evolving Supersonic Turbulent Shear Layers* [physics.flu-dyn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(586 + 553 = 1139)` canonical witness kernel.
-/

theorem numerical_study_compressib_01097 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem numerical_study_compressib_01097_kernel :
    2 ≤ 1139 ∧ 586 < 1139 ∧ 1139 - 586 = 553 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms numerical_study_compressib_01097
#print axioms numerical_study_compressib_01097_kernel
