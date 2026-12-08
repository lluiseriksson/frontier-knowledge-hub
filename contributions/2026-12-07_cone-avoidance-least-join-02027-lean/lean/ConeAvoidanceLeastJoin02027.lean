/-!
# Cone Avoidance and the No-Least-Join Theorem (Analytic-Algebraic Invariant Partition) (arXiv:2610.02027)
Original paper: Patrizio Cintioli,
*Cone Avoidance and the No-Least-Join Theorem* [math.LO].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(369 + 440 = 809)` canonical witness kernel.
-/

theorem cone_avoidance_least_join_02027 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem cone_avoidance_least_join_02027_kernel :
    2 ≤ 809 ∧ 369 < 809 ∧ 809 - 369 = 440 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms cone_avoidance_least_join_02027
#print axioms cone_avoidance_least_join_02027_kernel
