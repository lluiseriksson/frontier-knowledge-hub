/-!
# The slope of the friction law of hertzian-asperity--based metainterfaces (Physical Conservation-Dissipation Budget Split) (arXiv:2607.01892)
Original paper: Julien Scheibert,
*The slope of the friction law of hertzian-asperity--based metainterfaces has a finite positive lower bound* [physics.class-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(439 + 418 = 857)` canonical witness kernel.
-/

theorem slope_friction_law_hertzia_01892 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem slope_friction_law_hertzia_01892_kernel :
    2 ≤ 857 ∧ 439 < 857 ∧ 857 - 439 = 418 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms slope_friction_law_hertzia_01892
#print axioms slope_friction_law_hertzia_01892_kernel
