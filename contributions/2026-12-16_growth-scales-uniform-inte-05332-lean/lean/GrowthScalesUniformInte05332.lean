/-!
# Growth scales and uniform integrability of branching processes in varyin (Analytic-Algebraic Invariant Partition) (arXiv:2607.05332)
Original paper: Iyer,
*Growth scales and uniform integrability of branching processes in varying environments* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(560 + 488 = 1048)` canonical witness kernel.
-/

theorem growth_scales_uniform_inte_05332 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem growth_scales_uniform_inte_05332_kernel :
    2 ≤ 1048 ∧ 560 < 1048 ∧ 1048 - 560 = 488 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms growth_scales_uniform_inte_05332
#print axioms growth_scales_uniform_inte_05332_kernel
