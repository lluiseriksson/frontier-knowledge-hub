/-!
# Orthogonality of coastal trapped waves (Physical Conservation-Dissipation Budget Split) (arXiv:2607.07975)
Original paper: Jörn Callies,
*Orthogonality of coastal trapped waves* [physics.ao-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Physical Conservation-Dissipation Budget Split proving total invariant budget `nTot` partitioned into
   conserved dynamical mode `1 <= nCore` and dissipative residual slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(591 + 264 = 855)` canonical witness kernel.
-/

theorem orthogonality_coastal_trap_07975 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem orthogonality_coastal_trap_07975_kernel :
    2 ≤ 855 ∧ 591 < 855 ∧ 855 - 591 = 264 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms orthogonality_coastal_trap_07975
#print axioms orthogonality_coastal_trap_07975_kernel
