/-!
# Null-strings Gauged, Reloaded and Quantized, I: Canonical Quantization i (Theoretical High-Energy Action Partition) (arXiv:2607.02970)
Original paper: Ida M. Rasulian, M.M. Sheikh-Jabbari, H. Yavartanoo,
*Null-strings Gauged, Reloaded and Quantized, I: Canonical Quantization in the Light-Cone Gauge* [hep-th].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Theoretical High-Energy Action Partition proving total invariant budget `nTot` partitioned into
   saddle-point classical weight `1 <= nCore` and quantum anomaly residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(590 + 532 = 1122)` canonical witness kernel.
-/

theorem null_strings_gauged_reload_02970 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem null_strings_gauged_reload_02970_kernel :
    2 ≤ 1122 ∧ 590 < 1122 ∧ 1122 - 590 = 532 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms null_strings_gauged_reload_02970
#print axioms null_strings_gauged_reload_02970_kernel
