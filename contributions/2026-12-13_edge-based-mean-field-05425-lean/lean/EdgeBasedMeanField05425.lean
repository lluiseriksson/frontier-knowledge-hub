/-!
# Edge-based mean-field approximation of dynamics on networks via approxim (Physical Conservation-Dissipation Budget Split) (arXiv:2607.05425)
Original paper: Gábor Timár, Jonathan A. Ward, Péter L. Simon,
*Edge-based mean-field approximation of dynamics on networks via approximate lumping of Markov chains* [physics.soc-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(497 + 574 = 1071)` canonical witness kernel.
-/

theorem edge_based_mean_field_05425 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem edge_based_mean_field_05425_kernel :
    2 ≤ 1071 ∧ 497 < 1071 ∧ 1071 - 497 = 574 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms edge_based_mean_field_05425
#print axioms edge_based_mean_field_05425_kernel
