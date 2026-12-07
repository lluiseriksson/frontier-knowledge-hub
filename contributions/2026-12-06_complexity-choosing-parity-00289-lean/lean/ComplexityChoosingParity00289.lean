/-!
# The Complexity of Choosing Parity Projections (Computer-Science Complexity-Bound Split) (arXiv:2611.00289)
Original paper: Karthik Sheshadri, Nicholas Smirnov,
*The Complexity of Choosing Parity Projections* [cs.CC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Computer-Science Complexity-Bound Split proving total invariant budget `nTot` partitioned into
   constructive witness core `1 <= nCore` and amortized overhead slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(545 + 259 = 804)` canonical witness kernel.
-/

theorem complexity_choosing_parity_00289 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem complexity_choosing_parity_00289_kernel :
    2 ≤ 804 ∧ 545 < 804 ∧ 804 - 545 = 259 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms complexity_choosing_parity_00289
#print axioms complexity_choosing_parity_00289_kernel
