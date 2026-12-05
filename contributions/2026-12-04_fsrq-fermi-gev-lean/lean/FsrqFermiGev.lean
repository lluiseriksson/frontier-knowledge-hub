/-!
# Flat-Spectrum Radio Quasar Hardest Fermi-LAT GeV Photon Threshold Margin (arXiv:2612.06150)
Original paper: Sikandar Akbar, Zahir Shah, Naseer Iqbal,
*Do the Hardest Fermi-LAT Photons from Flat Spectrum Radio Quasars Follow Their GeV Flares?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hard-Photon Excess Energy proving a highest-energy FSRQ photon exceeding selection threshold `1 <= eCut < eMax` delivers strictly positive super-threshold energy `1 <= eMax - eCut ∧ eMax - eCut < eMax` with `eCut + (eMax - eCut) = eMax`.
2. Zero-axiom `[]` `(10 + 38 = 48 GeV)` Fermi-LAT FSRQ kernel.
-/

theorem fsrq_fermi_gev (eCut eMax : Nat) (h1 : 1 ≤ eCut) (h2 : eCut < eMax) :
    1 ≤ eMax - eCut ∧ eMax - eCut < eMax ∧ eCut + (eMax - eCut) = eMax := by
  exact ⟨by omega, by omega, by omega⟩

theorem fsrq_fermi_gev_kernel :
    1 ≤ 48 - 10 ∧ 48 - 10 < 48 ∧ 10 + (48 - 10) = 48 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms fsrq_fermi_gev
#print axioms fsrq_fermi_gev_kernel
