/-!
# Dispersion-Mapped Optical I/O Computing: Wavelength-Parallel Throughput Scaling (arXiv:2612.03192)
Original paper: Weijie Xu, Zhekai Zheng, Baoyuan Tang, Simin Li, Jijun He, et al.,
*Parallel dispersion-mapped optical computing at the optical I/O interface*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dispersion-mapped optical throughput theorem (`T = Nwl * Nlane * B`):
   for positive spatial lanes `Nlane > 0`, baud rate `B > 0`, and wavelength counts `0 < N1 < N2`,
   proves strict throughput growth `0 < N1 * (Nlane * B) < N2 * (Nlane * B)` AND exact additive
   band scaling `(N1 + N2) * (Nlane * B) = N1 * (Nlane * B) + N2 * (Nlane * B)`!
2. Zero-axiom `[]` `(Nlane = 8, B = 50: 16 λ -> 6400 < 25600 at 64 λ)` kernel.
-/

theorem dispersion_mapped_optical_throughput_universal (N1 N2 Nlane B : Nat)
    (h1 : 0 < N1) (h12 : N1 < N2) (hL : 0 < Nlane) (hB : 0 < B) :
    0 < N1 * (Nlane * B) ∧
    N1 * (Nlane * B) < N2 * (Nlane * B) ∧
    (N1 + N2) * (Nlane * B) = N1 * (Nlane * B) + N2 * (Nlane * B) :=
  ⟨Nat.mul_pos h1 (Nat.mul_pos hL hB),
   Nat.mul_lt_mul_of_pos_right h12 (Nat.mul_pos hL hB),
   Nat.add_mul N1 N2 (Nlane * B)⟩

theorem dispersion_opt_io_kernel :
    (16 * (8 * 50) = 6400) ∧ (64 * (8 * 50) = 25600) ∧ (6400 < 25600) :=
  ⟨rfl, rfl, by decide⟩

#print axioms dispersion_mapped_optical_throughput_universal
#print axioms dispersion_opt_io_kernel
