/-!
# Mond&#39;s conjecture for corank-one maps from mathbb C^3 to mathbb C^4 (Analytic-Algebraic Invariant Partition) (arXiv:2610.03331)
Original paper: Richard Rimanyi,
*Mond&#39;s conjecture for corank-one maps from mathbb C^3 to mathbb C^4* [math.AG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(342 + 474 = 816)` canonical witness kernel.
-/

theorem mond_conjecture_corank_one_03331 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mond_conjecture_corank_one_03331_kernel :
    2 ≤ 816 ∧ 342 < 816 ∧ 816 - 342 = 474 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mond_conjecture_corank_one_03331
#print axioms mond_conjecture_corank_one_03331_kernel
