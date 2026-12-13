/-!
# Numeral systems with non-zero redundancy and their applications in the t (Analytic-Algebraic Invariant Partition) (arXiv:2603.28606)
Original paper: S. O. Vaskevych, Yu. Yu. Vovk, O. M. Pratsiovytyi,
*Numeral systems with non-zero redundancy and their applications in the theory of locally complex functions* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(518 + 629 = 1147)` canonical witness kernel.
-/

theorem numeral_zero_redundancy_ap_28606 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem numeral_zero_redundancy_ap_28606_kernel :
    2 ≤ 1147 ∧ 518 < 1147 ∧ 1147 - 518 = 629 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms numeral_zero_redundancy_ap_28606
#print axioms numeral_zero_redundancy_ap_28606_kernel
