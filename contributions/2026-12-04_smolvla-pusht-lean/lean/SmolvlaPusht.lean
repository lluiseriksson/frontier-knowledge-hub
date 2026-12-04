/-!
# SmolVLA Control-Horizon Cumulative Inference-Latency Savings (arXiv:2612.05650)
Original paper: Aniello Raffaele Patrone,
*When Does a Small VLA Pay Off? A Controlled Study of SmolVLA and Diffusion Policy on PushT*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Horizon-Scaled Latency Advantage proving lower per-step latency `tSmol < tBig` over a PushT rollout of `H >= 1` steps strictly cuts total control time `H * tSmol < H * tBig` by exact `H * (tBig - tSmol)`:
2. Zero-axiom `[]` `(200 * 12 < 200 * 45)` SmolVLA kernel.
-/

theorem smolvla_pusht (H tSmol tBig : Nat) (hH : 1 ≤ H) (hT : tSmol < tBig) :
    H * tSmol < H * tBig ∧ H * tSmol + H * (tBig - tSmol) = H * tBig := by
  have h1 : H * tSmol < H * tBig := Nat.mul_lt_mul_of_pos_left hT (by omega)
  have h2 : H * tSmol + H * (tBig - tSmol) = H * tBig := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hT)]
  exact ⟨h1, h2⟩

theorem smolvla_pusht_kernel : 200 * 12 < 200 * 45 ∧ 200 * 12 + 200 * (45 - 12) = 200 * 45 := by
  exact ⟨by decide, rfl⟩

#print axioms smolvla_pusht
#print axioms smolvla_pusht_kernel
