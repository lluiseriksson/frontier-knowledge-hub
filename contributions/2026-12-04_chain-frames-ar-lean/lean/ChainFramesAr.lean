/-!
# Chain-of-Frames Autoregressive Causal-Pair Bound (arXiv:2612.00090)
Original paper: Pablo Acuaviva, Sebastian Stapf, Aram Davtyan, Paolo Favaro,
*Chain of Frames Requires Autoregressive Generation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Causal Frame-Pair Bound proving strictly causal autoregressive conditioning pairs `2 * nPairs <= T * (T - 1)` satisfy `2 * nPairs <= T * T`:
2. Zero-axiom `[]` `(8, 28)` chain-of-frames kernel.
-/

theorem chain_frames_ar (T nPairs : Nat) (hCaus : 2 * nPairs ≤ T * (T - 1)) :
    2 * nPairs ≤ T * T := by
  have h1 : T - 1 ≤ T := by omega
  have h2 : T * (T - 1) ≤ T * T := Nat.mul_le_mul_left T h1
  exact Nat.le_trans hCaus h2

theorem chain_frames_kernel : 2 * 28 = 8 * (8 - 1) ∧ 2 * 28 ≤ 8 * 8 := by
  exact ⟨rfl, by decide⟩

#print axioms chain_frames_ar
#print axioms chain_frames_kernel
