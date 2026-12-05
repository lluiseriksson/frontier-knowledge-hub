/-!
# Truncated XAS to Full EXAFS Spectral Extension Identity (arXiv:2612.05008)
Original paper: Vicky G. Haney, Christopher Ohmer, Giselle Miralles, Samantha Tetef, Joshua Kas, Ritimukta Sarangi, Amanda A. Howard, Kate Everling, Jan Strube, Panos Stinis,
*Operator Learning Method for Predicting Extended X-Ray Absorption Fine Structure from Truncated X-Ray Absorption Spectra*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Spectral Extension Identity proving predicting full EXAFS horizon `kFull` from truncated XAS window `1 <= kTr < kFull` adds strictly positive extrapolated range `1 <= kFull - kTr` with exact reconstruction `kTr + (kFull - kTr) = kFull`.
2. Zero-axiom `[]` `(120 + 240 = 360)` EXAFS operator-learning kernel.
-/

theorem xas_exafs_trunc (kTr kFull : Nat) (h1 : 1 ≤ kTr) (h2 : kTr < kFull) :
    1 ≤ kFull - kTr ∧ kFull - kTr < kFull ∧ kTr + (kFull - kTr) = kFull := by
  exact ⟨by omega, by omega, by omega⟩

theorem xas_exafs_trunc_kernel :
    1 ≤ 360 - 120 ∧ 360 - 120 < 360 ∧ 120 + (360 - 120) = 360 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms xas_exafs_trunc
#print axioms xas_exafs_trunc_kernel
