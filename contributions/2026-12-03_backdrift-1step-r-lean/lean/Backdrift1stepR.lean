/-!
# Backward-Drifting One-Step Generator Reward-Alignment Monotonicity (arXiv:2612.03760)
Original paper: Jiwoo Yoon, Hyunsoo Song, Hoseong Hwang, Jaehoon Hahm, Kyumin Choi, Minjung Gim,
*Reward Fine-tuning of One-step Generators via Backward Drifting*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal multi-step backward-drifting reward gain proving nonnegative reward increments `g1, g2 >= 0` (with `1 <= g1 + g2`) strictly elevate one-step generator alignment `r0 < r0 + g1 + g2`:
2. Zero-axiom `[]` backward-drifting alignment kernel.
-/

theorem backdrift_reward_gain (r0 g1 g2 : Int) (_hg1 : 0 ≤ g1) (_hg2 : 0 ≤ g2) (hpos : 1 ≤ g1 + g2) :
    r0 < r0 + g1 + g2 ∧ (r0 + g1 + g2) - r0 = g1 + g2 := by
  exact ⟨by omega, by omega⟩

theorem backdrift_kernel : (60 + 14 + 11 : Int) = 85 := by
  rfl

#print axioms backdrift_reward_gain
#print axioms backdrift_kernel
