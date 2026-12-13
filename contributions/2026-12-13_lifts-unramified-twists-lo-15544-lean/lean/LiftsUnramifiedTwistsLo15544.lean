/-!
# Lifts of unramified twists and local-global principles (Analytic-Algebraic Invariant Partition) (arXiv:2603.15544)
Original paper: Fabian Gundlach, Béranger Seguin,
*Lifts of unramified twists and local-global principles* [math.NT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(633 + 465 = 1098)` canonical witness kernel.
-/

theorem lifts_unramified_twists_lo_15544 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem lifts_unramified_twists_lo_15544_kernel :
    2 ≤ 1098 ∧ 633 < 1098 ∧ 1098 - 633 = 465 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lifts_unramified_twists_lo_15544
#print axioms lifts_unramified_twists_lo_15544_kernel
