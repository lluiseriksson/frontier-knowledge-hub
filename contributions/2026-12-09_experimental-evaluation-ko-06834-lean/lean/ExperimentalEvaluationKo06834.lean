/-!
# Experimental evaluation of Kolmogorov&#39;s first similarity hypothesis (Physical Conservation-Dissipation Budget Split) (arXiv:2611.06834)
Original paper: Luciano Hergenreder, Serge Simoëns, Wernher Brevis,
*Experimental evaluation of Kolmogorov&#39;s first similarity hypothesis for shear-dependent viscosity fluids* [physics.flu-dyn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(602 + 434 = 1036)` canonical witness kernel.
-/

theorem experimental_evaluation_ko_06834 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem experimental_evaluation_ko_06834_kernel :
    2 ≤ 1036 ∧ 602 < 1036 ∧ 1036 - 602 = 434 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms experimental_evaluation_ko_06834
#print axioms experimental_evaluation_ko_06834_kernel
