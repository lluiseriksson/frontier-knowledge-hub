/-!
# ProLA Proprioception-Aware Low-Rank VLA Parameter Dominance (arXiv:2612.01526)
Original paper: Josep Marques, Aecheon Jung, Woohyeok Bang, Soyun Choi, Seunggyu Kim, Taekyung Kim,
*ProLA: Proprioception-Aware Low-Rank Adaptation for Vision-Language-Action Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal proprioceptive-LoRA dominance proving for square VLA projections of width `1 <= d` and rank `2 * r < d`, low-rank adaptation `(d + d) * r` uses strictly fewer trainable parameters than dense fine-tuning `d * d` (`(d + d) * r < d * d`):
2. Zero-axiom `[]` `(64, 8)` ProLA kernel.
-/

theorem prola_rank_dom (d r : Nat) (hd : 1 ≤ d) (hr : 2 * r < d) :
    (d + d) * r < d * d := by
  have h1 : (d + d) * r = (2 * r) * d := by
    rw [Nat.add_mul, Nat.mul_comm d r, ← Nat.two_mul, Nat.mul_assoc]
  rw [h1]
  exact Nat.mul_lt_mul_of_pos_right hr (by omega)

theorem prola_kernel : (64 + 64) * 8 = 1024 ∧ 64 * 64 = 4096 := by
  exact ⟨rfl, rfl⟩

#print axioms prola_rank_dom
#print axioms prola_kernel
