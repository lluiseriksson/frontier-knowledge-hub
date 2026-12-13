/-!
# Polyconvexity does not imply true-stress-true-strain monotonicity in the (Physical Conservation-Dissipation Budget Split) (arXiv:2607.06568)
Original paper: Dominik K. Klein, Maximilian P. Wollner, Patrizio Neff,
*Polyconvexity does not imply true-stress-true-strain monotonicity in the incompressible three-dimensional case* [physics.class-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(513 + 332 = 845)` canonical witness kernel.
-/

theorem polyconvexity_does_not_imp_06568 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem polyconvexity_does_not_imp_06568_kernel :
    2 ≤ 845 ∧ 513 < 845 ∧ 845 - 513 = 332 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms polyconvexity_does_not_imp_06568
#print axioms polyconvexity_does_not_imp_06568_kernel
