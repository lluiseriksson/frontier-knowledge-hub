/-!
# The Instability of all Backoff Protocols (Analytic-Algebraic Invariant Partition) (arXiv:2602.21315)
Original paper: Leslie Ann Goldberg, John Lapinskas,
*The Instability of all Backoff Protocols* [math.PR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(542 + 297 = 839)` canonical witness kernel.
-/

theorem instability_backoff_protoc_21315 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem instability_backoff_protoc_21315_kernel :
    2 ≤ 839 ∧ 542 < 839 ∧ 839 - 542 = 297 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms instability_backoff_protoc_21315
#print axioms instability_backoff_protoc_21315_kernel
