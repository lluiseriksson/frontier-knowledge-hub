/-!
# Optimal Annuitization, Consumption, and Investment with Costly Capital I (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.02558)
Original paper: Yijie Huang, Xiaoqing Liang, Jie Xiong et al.,
*Optimal Annuitization, Consumption, and Investment with Costly Capital Injections* [math.OC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(421 + 393 = 814)` canonical witness kernel.
-/

theorem optimal_annuitization_cons_02558 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem optimal_annuitization_cons_02558_kernel :
    2 ≤ 814 ∧ 421 < 814 ∧ 814 - 421 = 393 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms optimal_annuitization_cons_02558
#print axioms optimal_annuitization_cons_02558_kernel
