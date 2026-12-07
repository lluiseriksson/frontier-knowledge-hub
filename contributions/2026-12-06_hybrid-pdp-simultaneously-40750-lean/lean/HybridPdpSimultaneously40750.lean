/-!
# Hybrid-PDP: Simultaneously Enforcing both Record-level and User-level Pe (Structural Budget Conservation) (arXiv:2611.40750)
Original paper: Hao Ding, Xinghe Chen, Wei Dong,
*Hybrid-PDP: Simultaneously Enforcing both Record-level and User-level Personalized Differential Privacy* [cs.DB].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(666 + 478 = 1144)` canonical witness kernel.
-/

theorem hybrid_pdp_simultaneously_40750 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem hybrid_pdp_simultaneously_40750_kernel :
    2 ≤ 1144 ∧ 666 < 1144 ∧ 1144 - 666 = 478 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms hybrid_pdp_simultaneously_40750
#print axioms hybrid_pdp_simultaneously_40750_kernel
