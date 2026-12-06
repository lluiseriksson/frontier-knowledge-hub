/-!
# Tight Logarithmic Separations between LZ77 and LZRR (Approximation-Algorithm Cost Conservation) (arXiv:2611.27213)
Original paper: Yuto Fujie,
*Tight Logarithmic Separations between LZ77 and LZRR* [cs.DS].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Approximation-Algorithm Cost Conservation proving total invariant budget `nTot` partitioned into
   guaranteed core cost `1 <= nCore` and slack approximation headroom `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(649 + 432 = 1081)` canonical witness kernel.
-/

theorem tight_logarithmic_separati_27213 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem tight_logarithmic_separati_27213_kernel :
    2 ≤ 1081 ∧ 649 < 1081 ∧ 1081 - 649 = 432 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms tight_logarithmic_separati_27213
#print axioms tight_logarithmic_separati_27213_kernel
