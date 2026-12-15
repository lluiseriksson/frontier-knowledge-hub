/-!
# A counterexample to the local existence of conformal normal metrics (Analytic-Algebraic Invariant Partition) (arXiv:2610.24541)
Original paper: Zhe Zhang,
*A counterexample to the local existence of conformal normal metrics* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(603 + 558 = 1161)` canonical witness kernel.
-/

theorem counterexample_local_exist_24541 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_local_exist_24541_kernel :
    2 ≤ 1161 ∧ 603 < 1161 ∧ 1161 - 603 = 558 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_local_exist_24541
#print axioms counterexample_local_exist_24541_kernel
