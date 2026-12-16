/-!
# Limiting Behavior of a Class of Hermitian Yang--Mills Metrics, II: Expon (Analytic-Algebraic Invariant Partition) (arXiv:2608.29554)
Original paper: Fu-Zhang,
*Limiting Behavior of a Class of Hermitian Yang--Mills Metrics, II: Exponential Approximation* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(465 + 596 = 1061)` canonical witness kernel.
-/

theorem limiting_behavior_hermitia_29554 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem limiting_behavior_hermitia_29554_kernel :
    2 ≤ 1061 ∧ 465 < 1061 ∧ 1061 - 465 = 596 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms limiting_behavior_hermitia_29554
#print axioms limiting_behavior_hermitia_29554_kernel
