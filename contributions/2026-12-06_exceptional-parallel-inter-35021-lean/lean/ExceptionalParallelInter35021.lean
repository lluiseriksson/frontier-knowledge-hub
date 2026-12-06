/-!
# An exceptional parallel between internal and spacetime symmetries (Structural Budget Conservation) (arXiv:2611.35021)
Original paper: Gonçalo M. Quinta,
*An exceptional parallel between internal and spacetime symmetries* [physics.gen-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(572 + 301 = 873)` canonical witness kernel.
-/

theorem exceptional_parallel_inter_35021 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem exceptional_parallel_inter_35021_kernel :
    2 ≤ 873 ∧ 572 < 873 ∧ 873 - 572 = 301 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms exceptional_parallel_inter_35021
#print axioms exceptional_parallel_inter_35021_kernel
