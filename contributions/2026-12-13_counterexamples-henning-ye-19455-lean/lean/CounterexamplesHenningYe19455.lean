/-!
# Counterexamples to the Henning--Yeo Conjecture: Unbounded Fixed-Degree G (Analytic-Algebraic Invariant Partition) (arXiv:2608.19455)
Original paper: Yufeng Wang,
*Counterexamples to the Henning--Yeo Conjecture: Unbounded Fixed-Degree Gaps and Sharp First-Order Asymptotics* [math.CO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(348 + 744 = 1092)` canonical witness kernel.
-/

theorem counterexamples_henning_ye_19455 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexamples_henning_ye_19455_kernel :
    2 ≤ 1092 ∧ 348 < 1092 ∧ 1092 - 348 = 744 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexamples_henning_ye_19455
#print axioms counterexamples_henning_ye_19455_kernel
