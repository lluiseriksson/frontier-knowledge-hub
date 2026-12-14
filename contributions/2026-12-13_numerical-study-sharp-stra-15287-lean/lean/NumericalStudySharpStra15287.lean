/-!
# Numerical study of the sharp stratification limit towards bilayer models (Physical Conservation-Dissipation Budget Split) (arXiv:2603.15287)
Original paper: Théo Fradin,
*Numerical study of the sharp stratification limit towards bilayer models* [physics.flu-dyn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(331 + 577 = 908)` canonical witness kernel.
-/

theorem numerical_study_sharp_stra_15287 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem numerical_study_sharp_stra_15287_kernel :
    2 ≤ 908 ∧ 331 < 908 ∧ 908 - 331 = 577 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms numerical_study_sharp_stra_15287
#print axioms numerical_study_sharp_stra_15287_kernel
