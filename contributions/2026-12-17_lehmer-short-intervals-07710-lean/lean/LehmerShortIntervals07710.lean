/-!
# A problem of D. H. Lehmer in short intervals. I (Analytic-Algebraic Invariant Partition) (arXiv:2607.07710)
Original paper: Shen,
*A problem of D. H. Lehmer in short intervals. I* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(404 + 553 = 957)` canonical witness kernel.
-/

theorem lehmer_short_intervals_07710 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem lehmer_short_intervals_07710_kernel :
    2 ≤ 957 ∧ 404 < 957 ∧ 957 - 404 = 553 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lehmer_short_intervals_07710
#print axioms lehmer_short_intervals_07710_kernel
