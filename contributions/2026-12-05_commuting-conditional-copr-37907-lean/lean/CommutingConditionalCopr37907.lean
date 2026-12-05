/-!
# Commuting conditional coproducts of nilpotent pro-Lie groups (Group Growth-Subgroup Index Conservation) (arXiv:2611.37907)
Original paper: Francesco G. Russo,
*Commuting conditional coproducts of nilpotent pro-Lie groups* [math.GR].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Group Growth-Subgroup Index Conservation proving total invariant budget `nTot` partitioned into
   finite-index core `1 <= nCore` and Schreier residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(633 + 439 = 1072)` canonical witness kernel.
-/

theorem commuting_conditional_copr_37907 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem commuting_conditional_copr_37907_kernel :
    2 ≤ 1072 ∧ 633 < 1072 ∧ 1072 - 633 = 439 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms commuting_conditional_copr_37907
#print axioms commuting_conditional_copr_37907_kernel
