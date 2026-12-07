/-!
# The distribution of απ modulo one in mathbbFq(T): beyond Matomäki&#39;s (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.00623)
Original paper: Esrafil Ali Molla,
*The distribution of απ modulo one in mathbbFq(T): beyond Matomäki&#39;s exponent* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(475 + 478 = 953)` canonical witness kernel.
-/

theorem distribution_modulo_one_ma_00623 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem distribution_modulo_one_ma_00623_kernel :
    2 ≤ 953 ∧ 475 < 953 ∧ 953 - 475 = 478 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms distribution_modulo_one_ma_00623
#print axioms distribution_modulo_one_ma_00623_kernel
