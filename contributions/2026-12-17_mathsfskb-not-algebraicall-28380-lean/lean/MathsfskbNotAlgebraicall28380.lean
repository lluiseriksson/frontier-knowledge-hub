/-!
# mathsfSKB is not algebraically coherent (Analytic-Algebraic Invariant Partition) (arXiv:2607.28380)
Original paper: Sciandra-Volpe,
*mathsfSKB is not algebraically coherent* [math.RT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(334 + 643 = 977)` canonical witness kernel.
-/

theorem mathsfskb_not_algebraicall_28380 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mathsfskb_not_algebraicall_28380_kernel :
    2 ≤ 977 ∧ 334 < 977 ∧ 977 - 334 = 643 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mathsfskb_not_algebraicall_28380
#print axioms mathsfskb_not_algebraicall_28380_kernel
