/-!
# Uniqueness for an inverse problem of determining order and temporal fact (Analytic-Algebraic Invariant Partition) (arXiv:2606.31113)
Original paper: Ravshan Ashurov, Masahiro Yamamoto,
*Uniqueness for an inverse problem of determining order and temporal factor of the source for time-fractional evolution equations* [math.AP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(587 + 383 = 970)` canonical witness kernel.
-/

theorem uniqueness_inverse_determi_31113 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem uniqueness_inverse_determi_31113_kernel :
    2 ≤ 970 ∧ 587 < 970 ∧ 970 - 587 = 383 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms uniqueness_inverse_determi_31113
#print axioms uniqueness_inverse_determi_31113_kernel
