/-!
# Mask-Driven Multi-Token Speech-LLM Decode-Step Speedup Law (arXiv:2612.06192)
Original paper: Haoning Xu, Zhaoqing Li, Shuang Liu, Huimeng Wang, Youjun Chen, Wenqian Cui, Jiajun Deng, Tianzi Wang, Wang Geng, Xiang Wen, Xunying Liu,
*Fast Training, Faster Inference: Mask-Driven Multi-Token Prediction for Speech LLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Multi-Token Decode Reduction proving predicting `2 <= k` audio tokens per forward step across `1 <= s` chunks strictly slashes decode steps `s < k * s` with exact saved forward passes `(k - 1) * s`:
2. Zero-axiom `[]` `(64 < 4 * 64 = 256, 64 + 3 * 64 = 256)` multi-token speech kernel.
-/

theorem mask_mtp_speech (k s : Nat) (hK : 2 ≤ k) (hS : 1 ≤ s) :
    s < k * s ∧ s + (k - 1) * s = k * s := by
  have h1 : 1 * s < k * s := Nat.mul_lt_mul_of_pos_right (by omega) (by omega)
  rw [Nat.one_mul] at h1
  have h2 : s + (k - 1) * s = k * s := by
    calc s + (k - 1) * s = 1 * s + (k - 1) * s := by rw [Nat.one_mul]
    _ = (1 + (k - 1)) * s := by rw [← Nat.add_mul]
    _ = k * s := by rw [Nat.add_sub_of_le (by omega)]
  exact ⟨h1, h2⟩

theorem mask_mtp_speech_kernel : 64 < 4 * 64 ∧ 64 + (4 - 1) * 64 = 4 * 64 := by
  exact ⟨by decide, rfl⟩

#print axioms mask_mtp_speech
#print axioms mask_mtp_speech_kernel
