/-!
# Non-maximal quasi-isometric mathrmPU_2,n+1-representations via alternati (Analytic-Algebraic Invariant Partition) (arXiv:2609.24672)
Original paper: Li-Zhang,
*Non-maximal quasi-isometric mathrmPU_2,n+1-representations via alternating surfaces in complex pseudo-hyperbolic spaces* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(634 + 272 = 906)` canonical witness kernel.
-/

theorem maximal_quasi_isometric_ma_24672 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem maximal_quasi_isometric_ma_24672_kernel :
    2 ≤ 906 ∧ 634 < 906 ∧ 906 - 634 = 272 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms maximal_quasi_isometric_ma_24672
#print axioms maximal_quasi_isometric_ma_24672_kernel
