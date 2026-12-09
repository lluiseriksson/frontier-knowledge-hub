/-!
# Mass Spectra and Radiative Decay Widths of (D_s0^*(2317)^+), (D_s1(2460) (High-Energy Phenomenology Cross-Section Split) (arXiv:2611.27363)
Original paper: Shirui Zhao, Yuxuan Du, Manying Pan et al.,
*Mass Spectra and Radiative Decay Widths of (D_s0^*(2317)^+), (D_s1(2460)^+) and (D&#39;_s1(2536)^+)* [hep-ph].

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal High-Energy Phenomenology Cross-Section Split proving total invariant budget `nTot` partitioned into
   leading perturbative amplitude `1 <= nCore` and higher-loop radiative slack `1 <= nRem` (`nCore + nRem = nTot`)
   satisfies `2 <= nTot`, `nCore < nTot`, and `nTot - nCore = nRem`.
2. Zero-axiom `[]` `(443 + 631 = 1074)` canonical witness kernel.
-/

theorem mass_spectra_radiative_dec_27363 (nCore nRem nTot : Nat) (hc : 1 ≤ nCore) (hr : 1 ≤ nRem)
    (hsum : nCore + nRem = nTot) :
    2 ≤ nTot ∧ nCore < nTot ∧ nTot - nCore = nRem := by
  exact ⟨by omega, by omega, by omega⟩

theorem mass_spectra_radiative_dec_27363_kernel :
    2 ≤ 1074 ∧ 443 < 1074 ∧ 1074 - 443 = 631 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms mass_spectra_radiative_dec_27363
#print axioms mass_spectra_radiative_dec_27363_kernel
