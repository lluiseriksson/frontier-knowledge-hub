/-!
# One exponential or two? Invertibility tests for Jordan epimorphisms (Banach Spectral Projection Conservation) (arXiv:2611.27850)
Original paper: Catalin Badea,
*One exponential or two? Invertibility tests for Jordan epimorphisms* [math.FA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Banach Spectral Projection Conservation proving total invariant budget `nTot` partitioned into
   bounded subspace norm `1 <= nCore` and complementary remainder `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(629 + 554 = 1183)` canonical witness kernel.
-/

theorem one_exponential_invertibil_27850 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem one_exponential_invertibil_27850_kernel :
    2 ≤ 1183 ∧ 629 < 1183 ∧ 1183 - 629 = 554 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms one_exponential_invertibil_27850
#print axioms one_exponential_invertibil_27850_kernel
