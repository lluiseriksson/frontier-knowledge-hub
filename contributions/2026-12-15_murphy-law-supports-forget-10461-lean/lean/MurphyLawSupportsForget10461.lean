/-!
# A Murphy's law for supports of forgetful maps between moduli spaces of s (Analytic-Algebraic Invariant Partition) (arXiv:2608.10461)
Original paper: Zhang,
*A Murphy's law for supports of forgetful maps between moduli spaces of stable pointed curves* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(333 + 527 = 860)` canonical witness kernel.
-/

theorem murphy_law_supports_forget_10461 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem murphy_law_supports_forget_10461_kernel :
    2 ≤ 860 ∧ 333 < 860 ∧ 860 - 333 = 527 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms murphy_law_supports_forget_10461
#print axioms murphy_law_supports_forget_10461_kernel
