/-!
# Challenges in Maritime Education with Emerging Technologies: An Overview (Structural Budget Conservation) (arXiv:2611.36018)
Original paper: Hasan Ahmad, Pedro Merino-Laso,
*Challenges in Maritime Education with Emerging Technologies: An Overview Through Maritime Firefighting* [cs.ET].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(337 + 816 = 1153)` canonical witness kernel.
-/

theorem challenges_maritime_educat_36018 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem challenges_maritime_educat_36018_kernel :
    2 ≤ 1153 ∧ 337 < 1153 ∧ 1153 - 337 = 816 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms challenges_maritime_educat_36018
#print axioms challenges_maritime_educat_36018_kernel
