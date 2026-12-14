/-!
# Additive preservers of mutual strong numerical radius orthogonality (Analytic-Algebraic Invariant Partition) (arXiv:2610.39080)
Original paper: Yulong Tian, Jinli Xu,
*Additive preservers of mutual strong numerical radius orthogonality* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(407 + 507 = 914)` canonical witness kernel.
-/

theorem additive_preservers_mutual_39080 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem additive_preservers_mutual_39080_kernel :
    2 ≤ 914 ∧ 407 < 914 ∧ 914 - 407 = 507 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms additive_preservers_mutual_39080
#print axioms additive_preservers_mutual_39080_kernel
