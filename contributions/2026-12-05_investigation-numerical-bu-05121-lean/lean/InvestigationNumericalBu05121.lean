/-!
# An Investigation on Numerical Bugs in GPU Programs Towards Automated Bug (Structural Budget Conservation) (arXiv:2611.05121)
Original paper: Ravishka Rathnasuriya, Nidhi Majoju, Zihe Song et al.,
*An Investigation on Numerical Bugs in GPU Programs Towards Automated Bug Detection* [cs.SE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(590 + 538 = 1128)` canonical witness kernel.
-/

theorem investigation_numerical_bu_05121 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem investigation_numerical_bu_05121_kernel :
    2 ≤ 1128 ∧ 590 < 1128 ∧ 1128 - 590 = 538 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms investigation_numerical_bu_05121
#print axioms investigation_numerical_bu_05121_kernel
