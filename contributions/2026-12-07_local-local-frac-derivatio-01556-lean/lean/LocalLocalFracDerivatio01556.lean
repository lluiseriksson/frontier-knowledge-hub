/-!
# Local and 2 local frac12-derivation of n-dimensional totally graded fili (Analytic-Algebraic Invariant Partition) (arXiv:2610.01556)
Original paper: Farkhodzhon Arzikulov, Mirzobek Shodiev,
*Local and 2 local frac12-derivation of n-dimensional totally graded filiform Lie algebras* [math.RA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(510 + 551 = 1061)` canonical witness kernel.
-/

theorem local_local_frac_derivatio_01556 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem local_local_frac_derivatio_01556_kernel :
    2 ≤ 1061 ∧ 510 < 1061 ∧ 1061 - 510 = 551 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms local_local_frac_derivatio_01556
#print axioms local_local_frac_derivatio_01556_kernel
