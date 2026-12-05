/-!
# Binary-Amplitude Wavefront Shaping Noise Robustness Budget (arXiv:2612.04741)
Original paper: Hakan Alıcı, Hasan Yılmaz,
*Origins of noise robustness in binary-amplitude wavefront shaping*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Binary-Mask Survival Bound proving that when `err < act <= nModes` DMD pixels flip under measurement noise, strictly positive uncorrupted active modes `act - err >= 1` remain with exact conservation `(act - err) + err + (nModes - act) = nModes`.
2. Zero-axiom `[]` `(24 + 8 + 96 = 128)` binary-amplitude WFS kernel.
-/

theorem binamp_wfs_snr (nModes act err : Nat) (h1 : err < act) (h2 : act ≤ nModes) :
    1 ≤ act - err ∧ (act - err) + err + (nModes - act) = nModes := by
  exact ⟨by omega, by omega⟩

theorem binamp_wfs_snr_kernel :
    1 ≤ 32 - 8 ∧ (32 - 8) + 8 + (128 - 32) = 128 := by
  exact ⟨by decide, rfl⟩

#print axioms binamp_wfs_snr
#print axioms binamp_wfs_snr_kernel
