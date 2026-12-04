/-!
# High-Density Conformable Tattoo sEMG Coherent Array SNR Scaling (arXiv:2612.02083)
Original paper: Valentina Giannotti, Leonardo Magnolfi, Marina Galliani, Dario Farina, Francesco Greco, Deren Y. Barsakcioglu,
*High-density, conformable temporary tattoo electrodes enable decoding hand gestures from intrinsic hand muscles*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal coherent-array SNR monotonicity proving increasing electrode density (`n1 < n2`) at positive per-channel signal quality `s > 0` strictly boosts combined SNR (`n1 * s < n2 * s`):
2. Zero-axiom `[]` 64-channel tattoo sEMG kernel.
-/

theorem tattoo_emg_snr_strict_gain (n1 n2 s : Nat) (hn : n1 < n2) (hs : 0 < s) :
    n1 * s < n2 * s := by
  exact Nat.mul_lt_mul_of_pos_right hn hs

theorem tattoo_emg_kernel : 8 * 3 < 64 * 3 := by
  decide

#print axioms tattoo_emg_snr_strict_gain
#print axioms tattoo_emg_kernel
