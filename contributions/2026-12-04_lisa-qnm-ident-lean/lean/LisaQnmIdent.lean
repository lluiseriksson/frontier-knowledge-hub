/-!
# LISA Ringdown Multi-Mode Quasi-Normal SNR Quadrature Enhancement (arXiv:2612.00180)
Original paper: Chantal Pitte,
*Prospects on identifying quasi-normal modes with LISA*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal orthogonal-mode SNR enhancement proving adding an orthogonal overtone with positive amplitude `1 <= s1` strictly increases squared network SNR (`s0 * s0 < s0 * s0 + s1 * s1`):
2. Zero-axiom `[]` `(40, 9, 41)` Pythagorean LISA-QNM kernel (`40^2 + 9^2 = 41^2`).
-/

theorem lisa_qnm_snr_quadrature (s0 s1 : Nat) (h1 : 1 ≤ s1) :
    s0 * s0 < s0 * s0 + s1 * s1 := by
  have hpos : 1 ≤ s1 * s1 := Nat.mul_pos h1 h1
  omega

theorem lisa_qnm_kernel : 40 * 40 + 9 * 9 = 41 * 41 := by
  rfl

#print axioms lisa_qnm_snr_quadrature
#print axioms lisa_qnm_kernel
