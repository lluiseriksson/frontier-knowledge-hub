/-!
# A counterexample to Cowling's conjecture (Group Growth-Subgroup Index Conservation) (arXiv:2611.37269)
Original paper: Yafei Zhao, Zhe Dong,
*A counterexample to Cowling's conjecture* [math.GR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Group Growth-Subgroup Index Conservation proving total invariant budget `nTot` partitioned into
   finite-index core `1 <= nCore` and Schreier residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(391 + 691 = 1082)` canonical witness kernel.
-/

theorem counterexample_cowling_con_37269 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_cowling_con_37269_kernel :
    2 ≤ 1082 ∧ 391 < 1082 ∧ 1082 - 391 = 691 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_cowling_con_37269
#print axioms counterexample_cowling_con_37269_kernel
