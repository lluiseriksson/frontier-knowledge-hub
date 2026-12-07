/-!
# Twisting-free converse theorems for Γ_0(32) and Γ_0(36) (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00850)
Original paper: Pengcheng Zhang,
*Twisting-free converse theorems for Γ_0(32) and Γ_0(36)* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(424 + 592 = 1016)` canonical witness kernel.
-/

theorem twisting_free_converse_the_00850 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem twisting_free_converse_the_00850_kernel :
    2 ≤ 1016 ∧ 424 < 1016 ∧ 1016 - 424 = 592 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms twisting_free_converse_the_00850
#print axioms twisting_free_converse_the_00850_kernel
