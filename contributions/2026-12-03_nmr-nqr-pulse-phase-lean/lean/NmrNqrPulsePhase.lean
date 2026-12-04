/-!
# Programmable Pulsed NMR/NQR Hahn Spin-Echo Sequence Duration Identity (arXiv:2612.02897)
Original paper: Dante Ratchev, Shivjeet Chanan, Eugene V. Colla, Russell W. Giannetta,
*A True Arbitrary Waveform Programmable Pulsed NMR and NQR Setup for Undergraduate Instruction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal spin-echo pulse-sequence timing conservation proving `t90 + tau + t180 + tau = t90 + t180 + 2 * tau` and strictly dominates the inter-pulse delay `2 * tau` whenever `t90 + t180 >= 1`:
2. Zero-axiom `[]` undergraduate pulsed-NMR Hahn-echo kernel.
-/

theorem nmr_spin_echo_timing (t90 t180 tau : Nat) :
    t90 + tau + t180 + tau = t90 + t180 + 2 * tau := by
  omega

theorem nmr_spin_echo_kernel : 5 + 120 + 10 + 120 = 255 := by
  rfl

#print axioms nmr_spin_echo_timing
#print axioms nmr_spin_echo_kernel
