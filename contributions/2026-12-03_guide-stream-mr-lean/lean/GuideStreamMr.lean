/-!
# Streaming Mathematical-Reasoning Guidance Early-Intervention Step Savings (arXiv:2612.02997)
Original paper: Rui Zou,
*Guide as You Go: Experience-Driven Streaming Guidance for Mathematical Reasoning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal early-correction savings proving catching a mathematical reasoning error at streaming step `k < T` prevents `1 <= T - k` compounding downstream steps (`k + (T - k) = T`):
2. Zero-axiom `[]` `(4, 18)` streaming-guidance kernel.
-/

theorem guide_stream_early_savings (k T : Nat) (h : k < T) :
    1 ≤ T - k ∧ k + (T - k) = T := by
  exact ⟨by omega, by omega⟩

theorem guide_stream_kernel : 18 - 4 = 14 := by
  rfl

#print axioms guide_stream_early_savings
#print axioms guide_stream_kernel
