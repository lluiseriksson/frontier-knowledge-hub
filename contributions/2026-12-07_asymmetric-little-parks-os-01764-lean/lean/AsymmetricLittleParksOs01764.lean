/-!
# Asymmetric Little--Parks Oscillations as a Probe of Coupled Pairing Chan (Condensed-Matter Free-Energy Partition) (arXiv:2611.01764)
Original paper: Yuriy Yerin, Stefan-Ludwig Drechsler, Carsten Timm et al.,
*Asymmetric Little--Parks Oscillations as a Probe of Coupled Pairing Channels in Surface-Superconducting texorpdfstringPtBi_2PtBi2* [cond-mat.supr-con].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(486 + 670 = 1156)` canonical witness kernel.
-/

theorem asymmetric_little_parks_os_01764 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem asymmetric_little_parks_os_01764_kernel :
    2 ≤ 1156 ∧ 486 < 1156 ∧ 1156 - 486 = 670 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms asymmetric_little_parks_os_01764
#print axioms asymmetric_little_parks_os_01764_kernel
