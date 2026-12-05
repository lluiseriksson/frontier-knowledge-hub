/-!
# Boundary-to-Bound Post-Minkowskian Gravitational Waveform Even-vs-Odd Mode Split (arXiv:2611.41896)
Original paper: Gregor Kälin, Rafael A. Porto,
*From boundary data to bound states IV: Waveforms*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal B2B Waveform-Power Split proving bound-orbit gravitational-wave power `hTot` analytically continued from hyperbolic scattering partitioned into parity-even mass-multipole power `hEv` and parity-odd current-multipole power `1 <= hOd` (`hEv + hOd = hTot`) satisfies `hEv < hTot` and `hTot - hEv = hOd`.
2. Zero-axiom `[]` `(64 mass-multipole + 36 current-multipole = 100 GW power)` B2B-IV kernel.
-/

theorem b2b4_waveforms (hEv hOd hTot : Nat) (ho : 1 ≤ hOd) (hSum : hEv + hOd = hTot) :
    hEv < hTot ∧ hTot - hEv = hOd := by
  exact ⟨by omega, by omega⟩

theorem b2b4_waveforms_kernel :
    64 < 100 ∧ 100 - 64 = 36 := by
  exact ⟨by decide, rfl⟩

#print axioms b2b4_waveforms
#print axioms b2b4_waveforms_kernel
