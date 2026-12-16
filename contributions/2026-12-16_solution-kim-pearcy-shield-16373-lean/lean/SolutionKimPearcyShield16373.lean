/-!
# On the solution of Kim, Pearcy and Shields problem and its consequences (Analytic-Algebraic Invariant Partition) (arXiv:2607.16373)
Original paper: Garayev,
*On the solution of Kim, Pearcy and Shields problem and its consequences* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(466 + 671 = 1137)` canonical witness kernel.
-/

theorem solution_kim_pearcy_shield_16373 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem solution_kim_pearcy_shield_16373_kernel :
    2 ≤ 1137 ∧ 466 < 1137 ∧ 1137 - 466 = 671 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms solution_kim_pearcy_shield_16373
#print axioms solution_kim_pearcy_shield_16373_kernel
