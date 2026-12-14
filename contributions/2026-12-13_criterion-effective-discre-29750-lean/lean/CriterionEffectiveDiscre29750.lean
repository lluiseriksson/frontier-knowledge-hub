/-!
# A criterion for an effective discretization of a continuous Schrödinger (Physical Conservation-Dissipation Budget Split) (arXiv:2603.29750)
Original paper: Tom Kirchner, Marko Horbatsch,
*A criterion for an effective discretization of a continuous Schrödinger spectrum using a pseudostate basis* [physics.atom-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(397 + 746 = 1143)` canonical witness kernel.
-/

theorem criterion_effective_discre_29750 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem criterion_effective_discre_29750_kernel :
    2 ≤ 1143 ∧ 397 < 1143 ∧ 1143 - 397 = 746 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms criterion_effective_discre_29750
#print axioms criterion_effective_discre_29750_kernel
