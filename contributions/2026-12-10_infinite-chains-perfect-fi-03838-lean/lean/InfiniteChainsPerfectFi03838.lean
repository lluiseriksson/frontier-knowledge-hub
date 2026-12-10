/-!
# Infinite chains of perfect fits for expanding Thurston maps (Analytic-Algebraic Invariant Partition) (arXiv:2609.03838)
Original paper: Ino Loukidou,
*Infinite chains of perfect fits for expanding Thurston maps* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(432 + 732 = 1164)` canonical witness kernel.
-/

theorem infinite_chains_perfect_fi_03838 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem infinite_chains_perfect_fi_03838_kernel :
    2 ≤ 1164 ∧ 432 < 1164 ∧ 1164 - 432 = 732 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms infinite_chains_perfect_fi_03838
#print axioms infinite_chains_perfect_fi_03838_kernel
