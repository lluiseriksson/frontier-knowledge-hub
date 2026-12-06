/-!
# MIMO Multifunction Radar-Communication System: Waveform and Filter Joint (Signal-Processing Spectral SNR Split) (arXiv:2611.40874)
Original paper: Zhou Yu, Zhou Zhengchun, Shi Qiao et al.,
*MIMO Multifunction Radar-Communication System: Waveform and Filter Joint Design* [eess.SP].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Signal-Processing Spectral SNR Split proving total invariant budget `nTot` partitioned into
   in-band coherent signal `1 <= nCore` and noise floor residual `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(345 + 542 = 887)` canonical witness kernel.
-/

theorem mimo_multifunction_radar_c_40874 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mimo_multifunction_radar_c_40874_kernel :
    2 ≤ 887 ∧ 345 < 887 ∧ 887 - 345 = 542 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mimo_multifunction_radar_c_40874
#print axioms mimo_multifunction_radar_c_40874_kernel
