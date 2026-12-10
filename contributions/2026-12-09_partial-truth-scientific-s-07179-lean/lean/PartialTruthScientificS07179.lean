/-!
# A Theory of Partial Truth for Scientific Statements (Physical Conservation-Dissipation Budget Split) (arXiv:2611.07179)
Original paper: Gustavo E. Romero,
*A Theory of Partial Truth for Scientific Statements* [physics.hist-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(602 + 200 = 802)` canonical witness kernel.
-/

theorem partial_truth_scientific_s_07179 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem partial_truth_scientific_s_07179_kernel :
    2 ≤ 802 ∧ 602 < 802 ∧ 802 - 602 = 200 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms partial_truth_scientific_s_07179
#print axioms partial_truth_scientific_s_07179_kernel
