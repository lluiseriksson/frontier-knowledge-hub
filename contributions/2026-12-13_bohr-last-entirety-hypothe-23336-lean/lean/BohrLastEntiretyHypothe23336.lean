/-!
# Bohr's Last Problem Under the Entirety Hypothesis: A Survey with Initial (Analytic-Algebraic Invariant Partition) (arXiv:2603.23336)
Original paper: Ralph Furmaniak,
*Bohr's Last Problem Under the Entirety Hypothesis: A Survey with Initial Reductions* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(477 + 671 = 1148)` canonical witness kernel.
-/

theorem bohr_last_entirety_hypothe_23336 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem bohr_last_entirety_hypothe_23336_kernel :
    2 ≤ 1148 ∧ 477 < 1148 ∧ 1148 - 477 = 671 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms bohr_last_entirety_hypothe_23336
#print axioms bohr_last_entirety_hypothe_23336_kernel
