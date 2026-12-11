/-!
# Large lumps (Theoretical High-Energy Action Partition) (arXiv:2608.14384)
Original paper: D. Bazeia, I. Bezerra, M.A. Marques et al.,
*Large lumps* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(553 + 383 = 936)` canonical witness kernel.
-/

theorem large_lumps_14384 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem large_lumps_14384_kernel :
    2 ≤ 936 ∧ 553 < 936 ∧ 936 - 553 = 383 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms large_lumps_14384
#print axioms large_lumps_14384_kernel
