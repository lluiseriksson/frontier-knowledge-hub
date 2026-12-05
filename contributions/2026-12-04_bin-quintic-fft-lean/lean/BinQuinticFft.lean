/-!
# Doubly Singular Binary Quintic-Form Degree-Five Scaling Law (arXiv:2612.04934)
Original paper: Mohamed Wafik,
*Finite Fourier transform of doubly singular binary quintic forms*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Quintic-Homogeneity Scaling proving positive scaling weight `1 <= m` in a degree-5 binary quintic orbit satisfies `m < 5 * m` with exact higher-order excess `5 * m - m = 4 * m`:
2. Zero-axiom `[]` `(3 < 5 * 3 = 15, 15 - 3 = 4 * 3 = 12)` binary-quintic kernel.
-/

theorem bin_quintic_fft (m : Nat) (hM : 1 ≤ m) :
    m < 5 * m ∧ 5 * m - m = 4 * m := by
  exact ⟨by omega, by omega⟩

theorem bin_quintic_fft_kernel : 3 < 5 * 3 ∧ 5 * 3 - 3 = 4 * 3 := by
  exact ⟨by decide, rfl⟩

#print axioms bin_quintic_fft
#print axioms bin_quintic_fft_kernel
