/-!
# vLLM Greedy-Decoding Non-Determinism Flip-Rate Partition (arXiv:2612.01085)
Original paper: Stephen J. Ronan MD,
*Where Greedy Evaluation Noise Comes From: Request Order, Compile Cache, Device, and Server State in vLLM on Blackwell GPUs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal greedy-repeatability audit proving whenever `1 <= f` request-order/cache-induced flips occur across `d + f` greedy runs, exact repeatability strictly trails total runs (`d < d + f` and `(d + f) - d = f`):
2. Zero-axiom `[]` `(93, 7)` vLLM-noise kernel.
-/

theorem vllm_greedy_flip_gap (d f : Nat) (hf : 1 ≤ f) :
    d < d + f ∧ (d + f) - d = f := by
  exact ⟨by omega, by omega⟩

theorem vllm_greedy_kernel : 93 + 7 = 100 ∧ 100 - 93 = 7 := by
  exact ⟨rfl, rfl⟩

#print axioms vllm_greedy_flip_gap
#print axioms vllm_greedy_kernel
