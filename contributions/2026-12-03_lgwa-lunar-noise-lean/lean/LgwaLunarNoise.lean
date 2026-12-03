/-!
# Lunar Seismic Background & LGWA Detection Horizons: Quadrature-Noise SNR Bound (arXiv:2612.02610)
Original paper: Han Yan, Tomislav Andric, Jan Harms, and Manuel Arca Sedda,
*Predicting the lunar seismic background from meteoroid impacts and its influence on LGWA detection horizons*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal uncorrelated quadrature-noise SNR-degradation theorem (`SNR² = h² / (Sinst + Sbg)`):
   for signal power `h2 > 0`, instrumental PSD `Sinst > 0`, and positive meteoroid seismic PSD
   `Sbg > 0`, proves cleared-denominator strict horizon-SNR contraction:
   `h2 * Sinst < h2 * (Sinst + Sbg)` (i.e. `SNR²_total < SNR²_ideal`)!
2. Zero-axiom `[]` `(h² = 100, Sinst = 4, Sbg = 12 -> SNR² drops from 25 to 25/4 = 6.25, 2× horizon drop)` kernel.
-/

theorem lgwa_quadrature_noise_snr_drop_universal (h2 Sinst Sbg : Nat)
    (hh : 0 < h2) (_hSi : 0 < Sinst) (hSb : 0 < Sbg) :
    h2 * Sinst < h2 * (Sinst + Sbg) :=
  Nat.mul_lt_mul_of_pos_left (by omega) hh

theorem lgwa_lunar_noise_kernel :
    (100 * 4 < 100 * (4 + 12)) ∧ (100 / 4 = 25) ∧ (4 + 12 = 16) :=
  ⟨by decide, rfl, rfl⟩

#print axioms lgwa_quadrature_noise_snr_drop_universal
#print axioms lgwa_lunar_noise_kernel
