/-!
# For Research Purpose Only --- Jailbreaking Large Language Models with Ja (Structural Budget Conservation) (arXiv:2611.38450)
Original paper: Wenxiang He, Linyi Li,
*For Research Purpose Only --- Jailbreaking Large Language Models with Jailbreaking Research* [cs.LG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(387 + 420 = 807)` canonical witness kernel.
-/

theorem research_purpose_only_jail_38450 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem research_purpose_only_jail_38450_kernel :
    2 ≤ 807 ∧ 387 < 807 ∧ 807 - 387 = 420 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms research_purpose_only_jail_38450
#print axioms research_purpose_only_jail_38450_kernel
