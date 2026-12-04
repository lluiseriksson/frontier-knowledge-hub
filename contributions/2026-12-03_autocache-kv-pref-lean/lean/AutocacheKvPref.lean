/-!
# AutoCache LLM Shared-Prefix KV-Cache Prefill-Compute Savings Identity (arXiv:2612.03651)
Original paper: Chi-Chih Chang, Chien-Yu Lin, Yahya Emara, Ziang Song, Zihao Lin, Xilai Dai,
*AutoCache: Agentic Search for LLM Prefix Cache Compression*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal prefix-caching savings identity proving caching a `P`-token shared prompt prefix across `R >= 1` LLM requests eliminates exact `P * (R - 1)` redundant prefill token evaluations (`P * R - P = P * (R - 1)`):
2. Zero-axiom `[]` 4,096-token 16-request prefix-cache kernel.
-/

theorem llm_prefix_cache_savings (P R : Nat) (hR : 1 ≤ R) :
    P * R - P = P * (R - 1) := by
  have h1 : P * R = P * (R - 1) + P := by
    rw [← Nat.mul_succ, Nat.succ_eq_add_one, Nat.sub_add_cancel hR]
  omega

theorem llm_prefix_cache_kernel : 4096 * 16 - 4096 = 4096 * 15 := by
  rfl

#print axioms llm_prefix_cache_savings
#print axioms llm_prefix_cache_kernel
