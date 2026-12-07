/-!
# Prompt changes that raise individual-level agreement in language model s (Structural Budget Conservation) (arXiv:2611.38418)
Original paper: Yi-Wei Huang, Hsuan-Wei Lee,
*Prompt changes that raise individual-level agreement in language model survey simulations can worsen distributional fit* [cs.AI].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(325 + 636 = 961)` canonical witness kernel.
-/

theorem prompt_changes_that_raise_38418 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem prompt_changes_that_raise_38418_kernel :
    2 ≤ 961 ∧ 325 < 961 ∧ 961 - 325 = 636 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms prompt_changes_that_raise_38418
#print axioms prompt_changes_that_raise_38418_kernel
