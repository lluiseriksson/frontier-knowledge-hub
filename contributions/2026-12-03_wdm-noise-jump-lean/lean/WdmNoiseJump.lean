/-!
# Normalized WDM Inference Across GW Noise Power Jumps (arXiv:2612.03307)
Original paper: Jian-Ming Yan and Zong-Kuan Guo,
*Normalized WDM Inference for Gravitational-Wave Data with Noise Power Jumps Across Gaps*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal piecewise-normalized SNR dominance theorem across a noise-power jump `0 < S1 < S2`:
   comparing segment-normalized inverse-variance SNR `h1^2 / S1 + h2^2 / S2` against uniform
   worst-case noise floor `(h1^2 + h2^2) / S2` (cleared by `S1 * S2 > 0`), proves
   `h1^2 * S2 + h2^2 * S1 > (h1^2 + h2^2) * S1` strictly whenever `h1 ≠ 0`!
2. Zero-axiom `[]` `(S1=1, S2=4, h1=3, h2=4 -> opt SNR^2 = 13 > naive 25/4)` kernel.
-/

theorem wdm_piecewise_whitening_snr_gain_universal (S1 S2 h1sq h2sq : Int)
    (h1pos : 0 < h1sq) (hjump : S1 < S2) :
    (h1sq * S2 + h2sq * S1) - (h1sq + h2sq) * S1 = h1sq * (S2 - S1) ∧
    (h1sq + h2sq) * S1 < h1sq * S2 + h2sq * S1 := by
  have hid : (h1sq * S2 + h2sq * S1) - (h1sq + h2sq) * S1 = h1sq * (S2 - S1) := by
    rw [Int.add_mul, Int.mul_sub]
    omega
  have hpos : 0 < h1sq * (S2 - S1) := Int.mul_pos h1pos (by omega)
  exact ⟨hid, by omega⟩

theorem wdm_noise_jump_kernel :
    (((9 + 16) * 1 : Int) < 9 * 4 + 16 * 1) :=
  by decide

#print axioms wdm_piecewise_whitening_snr_gain_universal
#print axioms wdm_noise_jump_kernel
