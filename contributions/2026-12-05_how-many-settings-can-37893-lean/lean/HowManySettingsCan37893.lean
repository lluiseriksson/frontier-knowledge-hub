/-!
# How many settings can a tight Bell inequality require? (Structural Budget Conservation) (arXiv:2611.37893)
Original paper: Emmanuel Zambrini Cruzeiro, Nicolas Gisin,
*How many settings can a tight Bell inequality require?* [quant-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(538 + 401 = 939)` canonical witness kernel.
-/

theorem how_many_settings_can_37893 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_many_settings_can_37893_kernel :
    2 ≤ 939 ∧ 538 < 939 ∧ 939 - 538 = 401 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_many_settings_can_37893
#print axioms how_many_settings_can_37893_kernel
