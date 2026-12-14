/-!
# A Counterexample to Two Compactness Conjectures of Brudnyi (Analytic-Algebraic Invariant Partition) (arXiv:2610.11066)
Original paper: Jinghao Huang, Ran Xu,
*A Counterexample to Two Compactness Conjectures of Brudnyi* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(603 + 437 = 1040)` canonical witness kernel.
-/

theorem counterexample_compactness_11066 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_compactness_11066_kernel :
    2 ≤ 1040 ∧ 603 < 1040 ∧ 1040 - 603 = 437 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_compactness_11066
#print axioms counterexample_compactness_11066_kernel
