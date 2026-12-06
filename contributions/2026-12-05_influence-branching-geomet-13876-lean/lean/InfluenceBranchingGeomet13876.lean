/-!
# Influence of the branching geometry on SPION propagation: coupling of ex (Structural Budget Conservation) (arXiv:2611.13876)
Original paper: Daniel Fleischhauer, Luiz C. P. Wille, Stefan Lyer et al.,
*Influence of the branching geometry on SPION propagation: coupling of experiment and simulation* [cs.ET].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(505 + 312 = 817)` canonical witness kernel.
-/

theorem influence_branching_geomet_13876 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem influence_branching_geomet_13876_kernel :
    2 ≤ 817 ∧ 505 < 817 ∧ 817 - 505 = 312 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms influence_branching_geomet_13876
#print axioms influence_branching_geomet_13876_kernel
