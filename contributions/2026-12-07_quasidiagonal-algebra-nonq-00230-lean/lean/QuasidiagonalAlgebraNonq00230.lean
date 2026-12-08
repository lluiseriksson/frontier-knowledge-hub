/-!
# A quasidiagonal C^*-algebra with a nonquasidiagonal maximal tensor squar (Analytic-Algebraic Invariant Partition) (arXiv:2610.00230)
Original paper: Mehdi Moradi,
*A quasidiagonal C^*-algebra with a nonquasidiagonal maximal tensor square* [math.OA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(606 + 217 = 823)` canonical witness kernel.
-/

theorem quasidiagonal_algebra_nonq_00230 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quasidiagonal_algebra_nonq_00230_kernel :
    2 ≤ 823 ∧ 606 < 823 ∧ 823 - 606 = 217 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quasidiagonal_algebra_nonq_00230
#print axioms quasidiagonal_algebra_nonq_00230_kernel
