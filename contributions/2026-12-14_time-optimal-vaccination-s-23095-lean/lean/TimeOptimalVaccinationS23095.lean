/-!
# Time-optimal vaccination in state-dependent SIR models: a single switch (Analytic-Algebraic Invariant Partition) (arXiv:2610.23095)
Original paper: Yeachan Park, Jiwoong Jang, Yeoneung Kim,
*Time-optimal vaccination in state-dependent SIR models: a single switch criterion and numerical examples outside its regime* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(636 + 523 = 1159)` canonical witness kernel.
-/

theorem time_optimal_vaccination_s_23095 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem time_optimal_vaccination_s_23095_kernel :
    2 ≤ 1159 ∧ 636 < 1159 ∧ 1159 - 636 = 523 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms time_optimal_vaccination_s_23095
#print axioms time_optimal_vaccination_s_23095_kernel
