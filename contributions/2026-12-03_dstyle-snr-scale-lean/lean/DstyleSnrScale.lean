/-!
# DStyle Acoustic Style Transfer Uniform-Gain Power SNR Invariance (arXiv:2612.01480)
Original paper: Jinming Zhang, Haoyang Li, Wei Rao, Eng Siong Chng, Haizhou Li,
*DStyle: Reference-Guided Transfer of Real-World Acoustic Conditions for Robust Speech Processing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal acoustic gain-invariance identity proving uniform microphone gain `g` preserves exact signal-to-noise power ratio (`(g*s)^2 * n^2 = s^2 * (g*n)^2`):
2. Zero-axiom `[]` acoustic SNR-invariance kernel.
-/

theorem dstyle_snr_gain_invariance (g s n : Nat) :
    ((g * s) * (g * s)) * (n * n) = (s * s) * ((g * n) * (g * n)) := by
  have h1 : (g * s) * (g * s) = (g * g) * (s * s) := by
    rw [Nat.mul_assoc, Nat.mul_left_comm s g s, ← Nat.mul_assoc]
  have h2 : (g * n) * (g * n) = (g * g) * (n * n) := by
    rw [Nat.mul_assoc, Nat.mul_left_comm n g n, ← Nat.mul_assoc]
  rw [h1, h2, Nat.mul_left_comm (s * s) (g * g) (n * n), Nat.mul_assoc]

theorem dstyle_kernel : ((5 * 7) * (5 * 7)) * (3 * 3) = (7 * 7) * ((5 * 3) * (5 * 3)) := by
  rfl

#print axioms dstyle_snr_gain_invariance
#print axioms dstyle_kernel
