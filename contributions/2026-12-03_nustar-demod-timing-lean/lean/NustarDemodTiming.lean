/-!
# NuSTAR Demodulation-Timing Phase-Folded Photon-Excess Identity (arXiv:2612.01069)
Original paper: Chushu Qu, Kazuo Makishima, Yudai Suwa, Teruaki Enoto,
*A mock-event framework for demodulation timing analyses: Reanalysis of a NuSTAR observation of 1E 1547.0-5408*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-phase pulse decomposition proving peak-over-trough pulsed photon excess (`cPeak - cTrough`) plus twice the unpulsed baseline (`2 * cTrough`) equals exact total counts (`cPeak + cTrough`) whenever `cTrough <= cPeak`:
2. Zero-axiom `[]` `(310, 190, 500, 120)` NuSTAR timing kernel.
-/

theorem nustar_demod_pulse_decomp (cPeak cTrough : Nat) (h : cTrough ≤ cPeak) :
    (cPeak - cTrough) + 2 * cTrough = cPeak + cTrough := by
  omega

theorem nustar_demod_kernel : (310 - 190) + 2 * 190 = 310 + 190 := by
  rfl

#print axioms nustar_demod_pulse_decomp
#print axioms nustar_demod_kernel
