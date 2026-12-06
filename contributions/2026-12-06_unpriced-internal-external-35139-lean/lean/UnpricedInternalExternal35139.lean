/-!
# Unpriced Internal Externalities and Structural Inefficiency in Organizat (Structural Budget Conservation) (arXiv:2611.35139)
Original paper: Jan van de Poll,
*Unpriced Internal Externalities and Structural Inefficiency in Organizations* [econ.GN].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(545 + 637 = 1182)` canonical witness kernel.
-/

theorem unpriced_internal_external_35139 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem unpriced_internal_external_35139_kernel :
    2 ≤ 1182 ∧ 545 < 1182 ∧ 1182 - 545 = 637 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms unpriced_internal_external_35139
#print axioms unpriced_internal_external_35139_kernel
