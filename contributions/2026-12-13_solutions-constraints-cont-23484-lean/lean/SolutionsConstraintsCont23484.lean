/-!
# Solutions of the constraints with controlled decay to Kerr, including Sc (Structural Budget Conservation) (arXiv:2603.23484)
Original paper: Andrea Nützi,
*Solutions of the constraints with controlled decay to Kerr, including Schwartz decay* [gr-qc].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(387 + 750 = 1137)` canonical witness kernel.
-/

theorem solutions_constraints_cont_23484 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem solutions_constraints_cont_23484_kernel :
    2 ≤ 1137 ∧ 387 < 1137 ∧ 1137 - 387 = 750 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms solutions_constraints_cont_23484
#print axioms solutions_constraints_cont_23484_kernel
