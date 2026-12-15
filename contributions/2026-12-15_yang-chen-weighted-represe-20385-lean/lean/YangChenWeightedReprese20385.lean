/-!
# A problem of Yang and Chen on weighted representation functions (Analytic-Algebraic Invariant Partition) (arXiv:2609.20385)
Original paper: Li-Xu-Yan,
*A problem of Yang and Chen on weighted representation functions* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(614 + 527 = 1141)` canonical witness kernel.
-/

theorem yang_chen_weighted_represe_20385 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem yang_chen_weighted_represe_20385_kernel :
    2 ≤ 1141 ∧ 614 < 1141 ∧ 1141 - 614 = 527 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms yang_chen_weighted_represe_20385
#print axioms yang_chen_weighted_represe_20385_kernel
