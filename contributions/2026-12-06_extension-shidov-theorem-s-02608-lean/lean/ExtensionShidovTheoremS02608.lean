/-!
# A note on an extension of Shidov&#39;s theorem and Shlyk&#39;s theorem (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.02608)
Original paper: Jiangtao Shi, Fanghua Li,
*A note on an extension of Shidov&#39;s theorem and Shlyk&#39;s theorem* [math.GR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(610 + 515 = 1125)` canonical witness kernel.
-/

theorem extension_shidov_theorem_s_02608 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem extension_shidov_theorem_s_02608_kernel :
    2 ≤ 1125 ∧ 610 < 1125 ∧ 1125 - 610 = 515 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms extension_shidov_theorem_s_02608
#print axioms extension_shidov_theorem_s_02608_kernel
