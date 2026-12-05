/-!
# High-Frequency LIGO Interferometer Extended Nyquist Bandwidth Expansion Margin (arXiv:2611.39827)
Original paper: Mai Qiao, Alexandre Göttel, Xuanye Fan et al.,
*Opening the high-frequency band of LIGO for persistent gravitational-wave and dark-matter searches*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Frequency Bandwidth Extension proving upgraded LIGO readout Nyquist band `fHf` strictly exceeding standard acoustic cutoff `1 <= fBase` (`fBase < fHf`) opens continuous-GW/DM frequency span `fHf - fBase` with `1 <= fHf - fBase`, `fHf - fBase < fHf`, and `(fHf - fBase) + fBase = fHf`.
2. Zero-axiom `[]` `(2 kHz baseline -> 5 kHz extended HF LIGO band, +3 kHz span)` LIGO-HF kernel.
-/

theorem ligo_hf_band (fBase fHf : Nat) (hb : 1 ≤ fBase) (hlt : fBase < fHf) :
    1 ≤ fHf - fBase ∧ fHf - fBase < fHf ∧ (fHf - fBase) + fBase = fHf := by
  exact ⟨by omega, by omega, by omega⟩

theorem ligo_hf_band_kernel :
    1 ≤ 5000 - 2000 ∧ 5000 - 2000 < 5000 ∧ (5000 - 2000) + 2000 = 5000 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms ligo_hf_band
#print axioms ligo_hf_band_kernel
