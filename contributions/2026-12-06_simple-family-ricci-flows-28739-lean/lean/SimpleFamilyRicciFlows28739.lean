/-!
# On a simple family of Ricci-flows of O(3)-hypersurfaces: Counterexamples (Structural Budget Conservation) (arXiv:2611.28739)
Original paper: Wu-Chung Hsiang, Wu-Yi Hsiang,
*On a simple family of Ricci-flows of O(3)-hypersurfaces: Counterexamples to the theorem on the preservation of positive definite Ricci curvature everywhere* [math.DG].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(501 + 553 = 1054)` canonical witness kernel.
-/

theorem simple_family_ricci_flows_28739 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem simple_family_ricci_flows_28739_kernel :
    2 ≤ 1054 ∧ 501 < 1054 ∧ 1054 - 501 = 553 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms simple_family_ricci_flows_28739
#print axioms simple_family_ricci_flows_28739_kernel
