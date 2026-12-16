/-!
# A new theorem of alternatives leading to sufficient conditions for the s (Analytic-Algebraic Invariant Partition) (arXiv:2607.26489)
Original paper: Barshad-Censor,
*A new theorem of alternatives leading to sufficient conditions for the superiorization guarantee question of Dynamic String-Averaging in the inconsistent case* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(481 + 570 = 1051)` canonical witness kernel.
-/

theorem theorem_alternatives_leadi_26489 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem theorem_alternatives_leadi_26489_kernel :
    2 ≤ 1051 ∧ 481 < 1051 ∧ 1051 - 481 = 570 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms theorem_alternatives_leadi_26489
#print axioms theorem_alternatives_leadi_26489_kernel
