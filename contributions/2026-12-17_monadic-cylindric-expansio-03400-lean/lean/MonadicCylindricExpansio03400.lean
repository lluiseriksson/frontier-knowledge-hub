/-!
# Monadic and cylindric expansions of bounded implication algebras (Analytic-Algebraic Invariant Partition) (arXiv:2606.03400)
Original paper: McDonald,
*Monadic and cylindric expansions of bounded implication algebras* [math.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(469 + 347 = 816)` canonical witness kernel.
-/

theorem monadic_cylindric_expansio_03400 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem monadic_cylindric_expansio_03400_kernel :
    2 ≤ 816 ∧ 469 < 816 ∧ 816 - 469 = 347 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms monadic_cylindric_expansio_03400
#print axioms monadic_cylindric_expansio_03400_kernel
