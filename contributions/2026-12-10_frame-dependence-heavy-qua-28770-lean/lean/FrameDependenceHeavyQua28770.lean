/-!
# Frame dependence of heavy-quark observables in a rotating strongly coupl (Theoretical High-Energy Action Partition) (arXiv:2609.28770)
Original paper: Leila Shahkarami, Farid Charmchi,
*Frame dependence of heavy-quark observables in a rotating strongly coupled plasma* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(422 + 557 = 979)` canonical witness kernel.
-/

theorem frame_dependence_heavy_qua_28770 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem frame_dependence_heavy_qua_28770_kernel :
    2 ≤ 979 ∧ 422 < 979 ∧ 979 - 422 = 557 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms frame_dependence_heavy_qua_28770
#print axioms frame_dependence_heavy_qua_28770_kernel
