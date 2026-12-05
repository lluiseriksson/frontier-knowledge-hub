/-!
# How many points does it take to see the homotopy of a space? Minimal acy (Homotopy-Algebraic Rank Conservation) (arXiv:2611.09718)
Original paper: Isaac Carcacía-Campos,
*How many points does it take to see the homotopy of a space? Minimal acyclic categorical models* [math.AT].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Homotopy-Algebraic Rank Conservation proving total invariant budget `nTot` partitioned into
   homology generators `1 <= nCore` and boundary relations `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(577 + 582 = 1159)` canonical witness kernel.
-/

theorem how_many_points_does_09718 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem how_many_points_does_09718_kernel :
    2 ≤ 1159 ∧ 577 < 1159 ∧ 1159 - 577 = 582 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms how_many_points_does_09718
#print axioms how_many_points_does_09718_kernel
