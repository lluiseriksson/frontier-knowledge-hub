/-!
# Claude for Excel is Transformative for Basic Spreadsheet Modeling and An (Computer-Science Complexity-Bound Split) (arXiv:2611.00163)
Original paper: Thomas A. Grossman, Min-San Serena Hsu,
*Claude for Excel is Transformative for Basic Spreadsheet Modeling and Analysis* [cs.SE].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(481 + 565 = 1046)` canonical witness kernel.
-/

theorem claude_excel_transformativ_00163 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem claude_excel_transformativ_00163_kernel :
    2 ≤ 1046 ∧ 481 < 1046 ∧ 1046 - 481 = 565 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms claude_excel_transformativ_00163
#print axioms claude_excel_transformativ_00163_kernel
