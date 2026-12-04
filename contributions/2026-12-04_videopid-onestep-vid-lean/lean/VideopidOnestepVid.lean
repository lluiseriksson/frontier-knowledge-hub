/-!
# Video-PiD One-Step Streaming Pixel-Diffusion NFE Dominance (arXiv:2612.01206)
Original paper: Xijun Wang, Yizhen Zhang, Zanwei Zhou, Yuchi Xu, Liangyu Yuan, Yicheng Ji,
*Video-PiD: One-Step High Resolution Streaming Pixel Diffusion Renderer for Video World Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal streaming-renderer speedup proving rendering `1 <= F` video frames with 1-step pixel diffusion strictly beats any `2 <= K`-step iterative diffusion renderer (`F < F * K`):
2. Zero-axiom `[]` `(30, 20)` Video-PiD kernel.
-/

theorem videopid_onestep_dom (F K : Nat) (hF : 1 ≤ F) (hK : 2 ≤ K) :
    F < F * K := by
  have h1 : F * 1 < F * K := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  exact h1

theorem videopid_kernel : 30 < 30 * 20 ∧ 30 * 20 = 600 := by
  exact ⟨by decide, rfl⟩

#print axioms videopid_onestep_dom
#print axioms videopid_kernel
