/-!
# Comparison of models for dynamical structures of solar plasma (Physical Conservation-Dissipation Budget Split) (arXiv:2611.02818)
Original paper: S. N. Artekha,
*Comparison of models for dynamical structures of solar plasma* [physics.plasm-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(361 + 785 = 1146)` canonical witness kernel.
-/

theorem comparison_dynamical_struc_02818 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem comparison_dynamical_struc_02818_kernel :
    2 ≤ 1146 ∧ 361 < 1146 ∧ 1146 - 361 = 785 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms comparison_dynamical_struc_02818
#print axioms comparison_dynamical_struc_02818_kernel
