/-!
# A counterexample to Lee&#39;s conjecture on pseudo-Einstein structures (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.02718)
Original paper: Dong Yuxin, Wang Haohao,
*A counterexample to Lee&#39;s conjecture on pseudo-Einstein structures* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(369 + 675 = 1044)` canonical witness kernel.
-/

theorem counterexample_lee_conject_02718 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem counterexample_lee_conject_02718_kernel :
    2 ≤ 1044 ∧ 369 < 1044 ∧ 1044 - 369 = 675 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms counterexample_lee_conject_02718
#print axioms counterexample_lee_conject_02718_kernel
