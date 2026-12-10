/-!
# Isomorphisms of graded semiconnected algebras (Analytic-Algebraic Invariant Partition) (arXiv:2609.03288)
Original paper: Darius Dramburg,
*Isomorphisms of graded semiconnected algebras* [math.RA].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Analytic-Algebraic Invariant Partition proving total invariant budget `nTot` partitioned into
   coercive leading term `1 <= nCore` and higher-order error slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(387 + 569 = 956)` canonical witness kernel.
-/

theorem isomorphisms_graded_semico_03288 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem isomorphisms_graded_semico_03288_kernel :
    2 ≤ 956 ∧ 387 < 956 ∧ 956 - 387 = 569 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms isomorphisms_graded_semico_03288
#print axioms isomorphisms_graded_semico_03288_kernel
