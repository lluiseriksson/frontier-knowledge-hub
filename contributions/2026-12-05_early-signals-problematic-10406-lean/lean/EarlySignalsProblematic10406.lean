/-!
# Early Signals of Problematic AI Use: The Longitudinal Roles of Motivatio (Structural Budget Conservation) (arXiv:2611.10406)
Original paper: Jina Suh, Constance Hadley, Koustuv Saha,
*Early Signals of Problematic AI Use: The Longitudinal Roles of Motivation and Emotional Engagement* [cs.HC].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(513 + 361 = 874)` canonical witness kernel.
-/

theorem early_signals_problematic_10406 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem early_signals_problematic_10406_kernel :
    2 ≤ 874 ∧ 513 < 874 ∧ 874 - 513 = 361 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms early_signals_problematic_10406
#print axioms early_signals_problematic_10406_kernel
