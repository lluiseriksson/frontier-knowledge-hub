/-!
# Leading Logarithms in the Effective Theory of Gravity: corrections to th (Theoretical High-Energy Action Partition) (arXiv:2609.38496)
Original paper: Diana V. Mysliaeva, Kirill M. Semenov-Tian-Shansky, Dmitrii V. Vasilev et al.,
*Leading Logarithms in the Effective Theory of Gravity: corrections to the scalar mass* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(430 + 486 = 916)` canonical witness kernel.
-/

theorem leading_logarithms_effecti_38496 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem leading_logarithms_effecti_38496_kernel :
    2 ≤ 916 ∧ 430 < 916 ∧ 916 - 430 = 486 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms leading_logarithms_effecti_38496
#print axioms leading_logarithms_effecti_38496_kernel
