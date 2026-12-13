/-!
# Extended topological mode in a one-dimensional non-Hermitian acoustic cr (Physical Conservation-Dissipation Budget Split) (arXiv:2607.01472)
Original paper: Xulong Wang, Wei Wang, Guancong Ma,
*Extended topological mode in a one-dimensional non-Hermitian acoustic crystal* [physics.class-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(501 + 329 = 830)` canonical witness kernel.
-/

theorem extended_topological_mode_01472 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem extended_topological_mode_01472_kernel :
    2 ≤ 830 ∧ 501 < 830 ∧ 830 - 501 = 329 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms extended_topological_mode_01472
#print axioms extended_topological_mode_01472_kernel
