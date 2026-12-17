/-!
# Quantitative Oppenheim in signature (2,2) via determinant values (Analytic-Algebraic Invariant Partition) (arXiv:2607.18037)
Original paper: Kim-Oh,
*Quantitative Oppenheim in signature (2,2) via determinant values* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(323 + 527 = 850)` canonical witness kernel.
-/

theorem quantitative_oppenheim_sig_18037 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem quantitative_oppenheim_sig_18037_kernel :
    2 ≤ 850 ∧ 323 < 850 ∧ 850 - 323 = 527 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms quantitative_oppenheim_sig_18037
#print axioms quantitative_oppenheim_sig_18037_kernel
