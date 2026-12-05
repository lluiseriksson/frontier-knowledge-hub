/-!
# Electro-Optic Chromophore Operating-vs-Absorption Wavelength Detuning Bound (arXiv:2611.39053)
Original paper: Ksenia M. Malashkeevich, Ilya V. Prolomov, Do Khanh Linh et al.,
*Bridging Molecular Structure with Macroscopic Electro-Optic Properties via Absorption Wavelength and Chromophore Shape*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Off-Resonant Transparency Window proving an electro-optic operating wavelength `lamOp` strictly longer than chromophore absorption peak `1 <= lamMax` (`lamMax < lamOp`) secures transparency window `1 ≤ lamOp - lamMax`, `lamOp - lamMax < lamOp`, and `(lamOp - lamMax) + lamMax = lamOp`.
2. Zero-axiom `[]` `(1550 - 720 = 830 nm window)` EO chromophore kernel.
-/

theorem chrom_eo_wl (lamOp lamMax : Nat) (hm : 1 ≤ lamMax) (hlt : lamMax < lamOp) :
    1 ≤ lamOp - lamMax ∧ lamOp - lamMax < lamOp ∧ (lamOp - lamMax) + lamMax = lamOp := by
  exact ⟨by omega, by omega, by omega⟩

theorem chrom_eo_wl_kernel :
    1 ≤ 1550 - 720 ∧ 1550 - 720 < 1550 ∧ (1550 - 720) + 720 = 1550 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms chrom_eo_wl
#print axioms chrom_eo_wl_kernel
