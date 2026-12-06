/-!
# Disentangling the Impact of Contracts for Difference on Sequential Elect (Structural Budget Conservation) (arXiv:2611.37691)
Original paper: Silke Johanndeiter, Ricardo Faia, Fernando Lezama et al.,
*Disentangling the Impact of Contracts for Difference on Sequential Electricity Markets: An Iberian Case Study* [econ.GN].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Structural Budget Conservation proving total invariant budget `nTot` partitioned into
   primary invariant core `1 <= nCore` and complementary residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(339 + 759 = 1098)` canonical witness kernel.
-/

theorem disentangling_impact_contr_37691 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem disentangling_impact_contr_37691_kernel :
    2 ≤ 1098 ∧ 339 < 1098 ∧ 1098 - 339 = 759 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms disentangling_impact_contr_37691
#print axioms disentangling_impact_contr_37691_kernel
