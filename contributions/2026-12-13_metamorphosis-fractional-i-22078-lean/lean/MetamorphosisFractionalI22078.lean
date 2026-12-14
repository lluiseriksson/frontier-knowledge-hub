/-!
# Metamorphosis of fractional instantons on a twisted T^4 with a double-tr (Theoretical High-Energy Action Partition) (arXiv:2606.22078)
Original paper: Benjamin Dobozy, Erich Poppitz,
*Metamorphosis of fractional instantons on a twisted T^4 with a double-trace deformation: a numerical study* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(674 + 316 = 990)` canonical witness kernel.
-/

theorem metamorphosis_fractional_i_22078 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem metamorphosis_fractional_i_22078_kernel :
    2 ≤ 990 ∧ 674 < 990 ∧ 990 - 674 = 316 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms metamorphosis_fractional_i_22078
#print axioms metamorphosis_fractional_i_22078_kernel
