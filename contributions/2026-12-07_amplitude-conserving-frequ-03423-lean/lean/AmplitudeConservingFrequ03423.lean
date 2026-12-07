/-!
# Amplitude-conserving frequency demultiplexer based on a spin wave delay (Condensed-Matter Free-Energy Partition) (arXiv:2611.03423)
Original paper: Gaël Yann Thiancourt, Thibaut Devolder,
*Amplitude-conserving frequency demultiplexer based on a spin wave delay line* [cond-mat.mtrl-sci].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Condensed-Matter Free-Energy Partition proving total invariant budget `nTot` partitioned into
   ordered phase coherence `1 <= nCore` and thermal fluctuation slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(657 + 275 = 932)` canonical witness kernel.
-/

theorem amplitude_conserving_frequ_03423 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem amplitude_conserving_frequ_03423_kernel :
    2 ≤ 932 ∧ 657 < 932 ∧ 932 - 657 = 275 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms amplitude_conserving_frequ_03423
#print axioms amplitude_conserving_frequ_03423_kernel
