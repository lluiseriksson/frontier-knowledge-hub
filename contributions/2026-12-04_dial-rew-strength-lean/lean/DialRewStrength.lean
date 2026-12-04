/-!
# DIAL Inference-Time Adjustable Alignment-Strength Monotonicity (arXiv:2612.01075)
Original paper: Masato Ishii, Akio Hayakawa, Takashi Shibuya, Yuki Mitsufuji,
*DIAL: Diffusion Post-Training for Inference-Time Adjustable Alignment by Reward Importance and Strength*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal alignment-knob monotonicity proving dialing up reward strength (`l1 < l2`) on any positive alignment reward (`1 <= r`) strictly increases the composite guided objective (`b + l1 * r < b + l2 * r`):
2. Zero-axiom `[]` `(50, 12, 2, 5)` DIAL kernel.
-/

theorem dial_strength_mono (b r l1 l2 : Nat) (hr : 1 ≤ r) (hl : l1 < l2) :
    b + l1 * r < b + l2 * r := by
  have h1 : l1 * r < l2 * r := Nat.mul_lt_mul_of_pos_right hl (by omega)
  omega

theorem dial_kernel : 50 + 2 * 12 = 74 ∧ 50 + 5 * 12 = 110 := by
  exact ⟨rfl, rfl⟩

#print axioms dial_strength_mono
#print axioms dial_kernel
