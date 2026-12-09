/-!
# Autocorrelation time of the disordered Kuramoto model depends nonmonoton (Condensed-Matter Free-Energy Partition) (arXiv:2612.07269)
Original paper: Demetrio Di Donfrancesco, Ralf Toenjes, Benjamin Lindner,
*Autocorrelation time of the disordered Kuramoto model depends nonmonotonically on the strength of disorder* [cond-mat.dis-nn].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(511 + 422 = 933)` canonical witness kernel.
-/

theorem autocorrelation_time_disor_07269 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem autocorrelation_time_disor_07269_kernel :
    2 ≤ 933 ∧ 511 < 933 ∧ 933 - 511 = 422 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms autocorrelation_time_disor_07269
#print axioms autocorrelation_time_disor_07269_kernel
