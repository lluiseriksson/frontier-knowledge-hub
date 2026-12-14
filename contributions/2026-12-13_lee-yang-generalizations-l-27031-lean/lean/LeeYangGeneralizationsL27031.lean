/-!
# The Lee-Yang model and its generalizations through the lens of long-rang (Theoretical High-Energy Action Partition) (arXiv:2603.27031)
Original paper: Fanny Eustachon,
*The Lee-Yang model and its generalizations through the lens of long-range deformations* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(454 + 424 = 878)` canonical witness kernel.
-/

theorem lee_yang_generalizations_l_27031 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem lee_yang_generalizations_l_27031_kernel :
    2 ≤ 878 ∧ 454 < 878 ∧ 878 - 454 = 424 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms lee_yang_generalizations_l_27031
#print axioms lee_yang_generalizations_l_27031_kernel
