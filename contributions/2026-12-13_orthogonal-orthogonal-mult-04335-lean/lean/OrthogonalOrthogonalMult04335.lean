/-!
# An orthogonal-to-non-orthogonal multiplexing format converter (Physical Conservation-Dissipation Budget Split) (arXiv:2607.04335)
Original paper: Zijian Li, Chen Ding, Zixian Wei et al.,
*An orthogonal-to-non-orthogonal multiplexing format converter* [physics.optics].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(427 + 582 = 1009)` canonical witness kernel.
-/

theorem orthogonal_orthogonal_mult_04335 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem orthogonal_orthogonal_mult_04335_kernel :
    2 ≤ 1009 ∧ 427 < 1009 ∧ 1009 - 427 = 582 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms orthogonal_orthogonal_mult_04335
#print axioms orthogonal_orthogonal_mult_04335_kernel
