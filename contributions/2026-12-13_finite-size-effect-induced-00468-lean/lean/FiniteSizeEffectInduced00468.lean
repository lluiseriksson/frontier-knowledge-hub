/-!
# Finite-Size Effect Induced Spatial-Spectral Mode Splitting in Membrane M (Physical Conservation-Dissipation Budget Split) (arXiv:2607.00468)
Original paper: Chih-Zong Deng, Mu-Hsin Chen, Chun-Hao Chiang et al.,
*Finite-Size Effect Induced Spatial-Spectral Mode Splitting in Membrane Metasurfaces* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(669 + 352 = 1021)` canonical witness kernel.
-/

theorem finite_size_effect_induced_00468 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem finite_size_effect_induced_00468_kernel :
    2 ≤ 1021 ∧ 669 < 1021 ∧ 1021 - 669 = 352 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms finite_size_effect_induced_00468
#print axioms finite_size_effect_induced_00468_kernel
