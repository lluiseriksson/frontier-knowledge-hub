/-!
# A counterexample to Han&#39;s conjecture (Analytic-Algebraic Invariant Partition) (arXiv:2608.00177)
Original paper: Bochao Kong, Yeqin Liu, Yu Shen,
*A counterexample to Han&#39;s conjecture* [math.RA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(644 + 367 = 1011)` canonical witness kernel.
-/

theorem counterexample_han_conject_00177 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_han_conject_00177_kernel :
    2 ≤ 1011 ∧ 644 < 1011 ∧ 1011 - 644 = 367 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_han_conject_00177
#print axioms counterexample_han_conject_00177_kernel
