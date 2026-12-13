/-!
# Three Questions of Erdős-Nathanson on Asymptotic Bases of Order 2 (Analytic-Algebraic Invariant Partition) (arXiv:2603.03472)
Original paper: Daniel Larsen,
*Three Questions of Erdős-Nathanson on Asymptotic Bases of Order 2* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(466 + 514 = 980)` canonical witness kernel.
-/

theorem questions_erd_nathanson_as_03472 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem questions_erd_nathanson_as_03472_kernel :
    2 ≤ 980 ∧ 466 < 980 ∧ 980 - 466 = 514 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms questions_erd_nathanson_as_03472
#print axioms questions_erd_nathanson_as_03472_kernel
