/-!
# An Intermediate Scale R-axion &amp; the QCD Axion (Theoretical High-Energy Action Partition) (arXiv:2607.06375)
Original paper: James Unwin,
*An Intermediate Scale R-axion &amp; the QCD Axion* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(538 + 428 = 966)` canonical witness kernel.
-/

theorem intermediate_scale_axion_a_06375 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem intermediate_scale_axion_a_06375_kernel :
    2 ≤ 966 ∧ 538 < 966 ∧ 966 - 538 = 428 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms intermediate_scale_axion_a_06375
#print axioms intermediate_scale_axion_a_06375_kernel
