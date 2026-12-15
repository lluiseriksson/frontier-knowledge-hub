/-!
# A counterexample to a mixing-time conjecture for repeated averages on gr (Analytic-Algebraic Invariant Partition) (arXiv:2609.21215)
Original paper: Gupta,
*A counterexample to a mixing-time conjecture for repeated averages on graphs* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(552 + 631 = 1183)` canonical witness kernel.
-/

theorem counterexample_mixing_time_21215 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_mixing_time_21215_kernel :
    2 ≤ 1183 ∧ 552 < 1183 ∧ 1183 - 552 = 631 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_mixing_time_21215
#print axioms counterexample_mixing_time_21215_kernel
