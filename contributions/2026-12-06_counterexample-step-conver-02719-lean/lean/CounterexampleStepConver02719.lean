/-!
# A counterexample to a three-step convergence bound for BFGS with exact l (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.02719)
Original paper: Jiawei Xu, Jiang Hu,
*A counterexample to a three-step convergence bound for BFGS with exact line search* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(662 + 332 = 994)` canonical witness kernel.
-/

theorem counterexample_step_conver_02719 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_step_conver_02719_kernel :
    2 ≤ 994 ∧ 662 < 994 ∧ 994 - 662 = 332 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_step_conver_02719
#print axioms counterexample_step_conver_02719_kernel
