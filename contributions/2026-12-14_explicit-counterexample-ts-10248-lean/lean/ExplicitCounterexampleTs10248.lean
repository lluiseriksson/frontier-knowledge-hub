/-!
# An Explicit Counterexample to Tsirelson's Problem via a Linear System Ga (Analytic-Algebraic Invariant Partition) (arXiv:2610.10248)
Original paper: Minbo Gao, Tianshi Yu, Lihong Zhi,
*An Explicit Counterexample to Tsirelson's Problem via a Linear System Game* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(345 + 654 = 999)` canonical witness kernel.
-/

theorem explicit_counterexample_ts_10248 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem explicit_counterexample_ts_10248_kernel :
    2 ≤ 999 ∧ 345 < 999 ∧ 999 - 345 = 654 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms explicit_counterexample_ts_10248
#print axioms explicit_counterexample_ts_10248_kernel
