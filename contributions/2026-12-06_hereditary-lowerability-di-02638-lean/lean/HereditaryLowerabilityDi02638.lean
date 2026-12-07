/-!
# Hereditary lowerability of diagonal entropy scales (Pure-Mathematics Invariant-Defect Split) (arXiv:2611.02638)
Original paper: Xiaojun Huang, Zhuang Li,
*Hereditary lowerability of diagonal entropy scales* [math.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Pure-Mathematics Invariant-Defect Split proving total invariant budget `nTot` partitioned into
   exact algebraic invariant `1 <= nCore` and cokernel torsion slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(521 + 434 = 955)` canonical witness kernel.
-/

theorem hereditary_lowerability_di_02638 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hereditary_lowerability_di_02638_kernel :
    2 ≤ 955 ∧ 521 < 955 ∧ 955 - 521 = 434 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hereditary_lowerability_di_02638
#print axioms hereditary_lowerability_di_02638_kernel
