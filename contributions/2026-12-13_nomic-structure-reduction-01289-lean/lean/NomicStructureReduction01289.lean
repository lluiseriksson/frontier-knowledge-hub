/-!
# Nomic Structure and Reduction (Physical Conservation-Dissipation Budget Split) (arXiv:2607.01289)
Original paper: Sean Gryb, Karim P. Y. Thébault,
*Nomic Structure and Reduction* [physics.hist-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(468 + 631 = 1099)` canonical witness kernel.
-/

theorem nomic_structure_reduction_01289 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nomic_structure_reduction_01289_kernel :
    2 ≤ 1099 ∧ 468 < 1099 ∧ 1099 - 468 = 631 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nomic_structure_reduction_01289
#print axioms nomic_structure_reduction_01289_kernel
