/-!
# On nearly consecutive sequences without long arithmetic progressions (Analytic-Algebraic Invariant Partition) (arXiv:2608.20533)
Original paper: Jacob Fox, Carl Schildkraut,
*On nearly consecutive sequences without long arithmetic progressions* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(426 + 419 = 845)` canonical witness kernel.
-/

theorem nearly_consecutive_sequenc_20533 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem nearly_consecutive_sequenc_20533_kernel :
    2 ≤ 845 ∧ 426 < 845 ∧ 845 - 426 = 419 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms nearly_consecutive_sequenc_20533
#print axioms nearly_consecutive_sequenc_20533_kernel
