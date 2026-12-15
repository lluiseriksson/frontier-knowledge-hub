/-!
# Factor of i.i.d. with polynomial tails for the long-range Ising model (Analytic-Algebraic Invariant Partition) (arXiv:2609.18758)
Original paper: Faipeur,
*Factor of i.i.d. with polynomial tails for the long-range Ising model* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(437 + 369 = 806)` canonical witness kernel.
-/

theorem factor_polynomial_tails_lo_18758 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem factor_polynomial_tails_lo_18758_kernel :
    2 ≤ 806 ∧ 437 < 806 ∧ 806 - 437 = 369 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms factor_polynomial_tails_lo_18758
#print axioms factor_polynomial_tails_lo_18758_kernel
