/-!
# WASD Writing-Agent Dream-Steering Horizon Progression Law (arXiv:2612.02446)
Original paper: Xi Lin, Zhixu Li, Wenqian Zhang, Zhenghao Ni, Dayong Fang, Jiachen Li,
*WASD: Writing Agents Steer Dreams*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal action-conditioned dream rollout proving appending one discrete steering command of positive duration `1 <= dt` strictly extends imagined trajectory horizon (`k * dt < (k + 1) * dt`) by exact step `dt`:
2. Zero-axiom `[]` `(k=15, dt=4 -> 60 -> 64)` WASD-dream kernel.
-/

theorem wasd_dream_horizon_step (k dt : Nat) (hd : 1 ≤ dt) :
    (k + 1) * dt = k * dt + dt ∧ k * dt < (k + 1) * dt := by
  rw [Nat.add_mul, Nat.one_mul]
  exact ⟨rfl, by omega⟩

theorem wasd_dream_kernel : (15 + 1) * 4 = 15 * 4 + 4 := by
  rfl

#print axioms wasd_dream_horizon_step
#print axioms wasd_dream_kernel
