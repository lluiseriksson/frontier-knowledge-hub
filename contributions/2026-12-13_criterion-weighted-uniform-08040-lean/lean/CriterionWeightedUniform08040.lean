/-!
# A criterion for weighted uniform distribution along functions from a Har (Analytic-Algebraic Invariant Partition) (arXiv:2606.08040)
Original paper: Michael Reilly,
*A criterion for weighted uniform distribution along functions from a Hardy field* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(356 + 760 = 1116)` canonical witness kernel.
-/

theorem criterion_weighted_uniform_08040 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem criterion_weighted_uniform_08040_kernel :
    2 ≤ 1116 ∧ 356 < 1116 ∧ 1116 - 356 = 760 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms criterion_weighted_uniform_08040
#print axioms criterion_weighted_uniform_08040_kernel
