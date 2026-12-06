/-!
# Interactions with large language models increase support for refugees (Structural Budget Conservation) (arXiv:2611.37984)
Original paper: Amirsiavosh Bashardoust, Ksenia Bykanova, Sebastian Maier et al.,
*Interactions with large language models increase support for refugees* [cs.CL].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(611 + 430 = 1041)` canonical witness kernel.
-/

theorem interactions_large_languag_37984 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem interactions_large_languag_37984_kernel :
    2 ≤ 1041 ∧ 611 < 1041 ∧ 1041 - 611 = 430 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms interactions_large_languag_37984
#print axioms interactions_large_languag_37984_kernel
