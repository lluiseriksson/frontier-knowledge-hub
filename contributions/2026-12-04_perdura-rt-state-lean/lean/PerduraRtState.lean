/-!
# Perdura Runtime-Managed State Offloading Prompt-Token Savings Bound (arXiv:2612.05288)
Original paper: Haoyu Wang, Zhen Wang, Zhiyu Yang, Hanqing Wang, Kaichen Huang, Shuo Wang, Bo An,
*Perdura: The Model Decides, the Runtime Keeps State*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Runtime-State Offloading Bound proving keeping `tState >= 1` persistent state tokens inside the deterministic runtime (`tDec + tState = tFull`) strictly cuts per-turn LLM context across `k >= 1` agent turns: `k * tDec < k * tFull`:
2. Zero-axiom `[]` `(tDec = 200, tState = 1800, tFull = 2000, k = 10)` Perdura runtime kernel.
-/

theorem perdura_rt_state (tDec tState tFull k : Nat)
    (hPart : tDec + tState = tFull) (hOff : 1 ≤ tState) (hK : 1 ≤ k) :
    tDec < tFull ∧ k * tDec < k * tFull := by
  have hLt : tDec < tFull := by omega
  have hMul : k * tDec < k * tFull := Nat.mul_lt_mul_of_pos_left hLt (by omega)
  exact ⟨hLt, hMul⟩

theorem perdura_rt_kernel : 200 + 1800 = 2000 ∧ 10 * 200 < 10 * 2000 := by
  exact ⟨rfl, by decide⟩

#print axioms perdura_rt_state
#print axioms perdura_rt_kernel
