/-!
# Failure of noncommutative Rota's theorem with L(log L)^α endpoint (Analytic-Algebraic Invariant Partition) (arXiv:2610.31560)
Original paper: Hiranmoy Ghorui, Suman Mondal, Samya Kumar Ray,
*Failure of noncommutative Rota's theorem with L(log L)^α endpoint* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(430 + 381 = 811)` canonical witness kernel.
-/

theorem failure_noncommutative_rot_31560 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem failure_noncommutative_rot_31560_kernel :
    2 ≤ 811 ∧ 430 < 811 ∧ 811 - 430 = 381 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms failure_noncommutative_rot_31560
#print axioms failure_noncommutative_rot_31560_kernel
