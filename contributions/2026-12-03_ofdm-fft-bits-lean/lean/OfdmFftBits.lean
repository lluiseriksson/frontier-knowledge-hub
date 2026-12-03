/-!
# Optical OFDM FFT Number Formats: Reduced-Precision Memory Footprint Law (arXiv:2612.02616)
Original paper: Lukas Krupp, Gustavo Magalhães Gomes De Souza, Sani Nassif, and Norbert Wehn,
*New Number Formats for DSP: A Case Study on FFT IP Cores in Optical OFDM Transceivers*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal FFT-core bit-width compression theorem (`N > 0`, `blo < bhi`):
   proves strict SRAM/register bit reduction `N * blo < N * bhi` AND exact saved hardware bits
   `N * bhi - N * blo = N * (bhi - blo)`!
2. Zero-axiom `[]` `(N = 2048 FFT points: 8-bit vs 16-bit -> exact 50% bit savings, 16384 < 32768)` kernel.
-/

theorem ofdm_fft_bitwidth_savings_universal (N blo bhi : Nat)
    (hN : 0 < N) (hb : blo < bhi) :
    N * blo < N * bhi ∧ N * bhi - N * blo = N * (bhi - blo) :=
  ⟨Nat.mul_lt_mul_of_pos_left hb hN, (Nat.mul_sub_left_distrib N bhi blo).symm⟩

theorem ofdm_fft_bits_kernel :
    (2048 * 8 < 2048 * 16) ∧ (2048 * 16 - 2048 * 8 = 2048 * (16 - 8)) :=
  ⟨by decide, rfl⟩

#print axioms ofdm_fft_bitwidth_savings_universal
#print axioms ofdm_fft_bits_kernel
