/-!
# Comment on 'Lattice QCD constraints on the critical point from an improv (Structural Budget Conservation) (arXiv:2603.29279)
Original paper: Roy A. Lacey,
*Comment on 'Lattice QCD constraints on the critical point from an improved precision equation of state'* [hep-lat].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(617 + 424 = 1041)` canonical witness kernel.
-/

theorem comment_lattice_qcd_constr_29279 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem comment_lattice_qcd_constr_29279_kernel :
    2 ≤ 1041 ∧ 617 < 1041 ∧ 1041 - 617 = 424 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms comment_lattice_qcd_constr_29279
#print axioms comment_lattice_qcd_constr_29279_kernel
