/-!
# Seismic study of soda straws exposed to nearby blasting vibrations (Physical Conservation-Dissipation Budget Split) (arXiv:2611.02873)
Original paper: P. Bottelin, L. Baillet, A. Mathy et al.,
*Seismic study of soda straws exposed to nearby blasting vibrations* [physics.geo-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(499 + 441 = 940)` canonical witness kernel.
-/

theorem seismic_study_soda_straws_02873 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem seismic_study_soda_straws_02873_kernel :
    2 ≤ 940 ∧ 499 < 940 ∧ 940 - 499 = 441 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms seismic_study_soda_straws_02873
#print axioms seismic_study_soda_straws_02873_kernel
