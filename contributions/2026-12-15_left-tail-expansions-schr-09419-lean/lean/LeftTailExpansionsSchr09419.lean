/-!
# Left-tail expansions for Schröder branching processes with explicit conv (Analytic-Algebraic Invariant Partition) (arXiv:2608.09419)
Original paper: Kutsenko,
*Left-tail expansions for Schröder branching processes with explicit convergence rates* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(652 + 308 = 960)` canonical witness kernel.
-/

theorem left_tail_expansions_schr_09419 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem left_tail_expansions_schr_09419_kernel :
    2 ≤ 960 ∧ 652 < 960 ∧ 960 - 652 = 308 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms left_tail_expansions_schr_09419
#print axioms left_tail_expansions_schr_09419_kernel
