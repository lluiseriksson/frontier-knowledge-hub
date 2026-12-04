/-!
# Global-Preference LLM Reranking Pairwise-Comparison Increment Identity (arXiv:2612.02056)
Original paper: Lei Huang, Jingrong Xie, Peiying Wang, Jiawei Li, Xianglong Zhai,
*Beyond Pointwise: Learning Global Ranking Preferences for Efficient LLM Reranking*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal ordered-pair reranking recurrence proving inserting one candidate document into a `k`-document ranking list (`1 <= k`) adds `2 * k` ordered comparisons (`k * (k - 1) + 2 * k = (k + 1) * k`):
2. Zero-axiom `[]` `k = 12` (`132 + 24 = 156`, `66 -> 78` pairs) global-rerank kernel.
-/

theorem global_rerank_pair_step (k : Nat) (hk : 1 ≤ k) :
    k * (k - 1) + 2 * k = (k + 1) * k := by
  have h1 : k * (k - 1) + k * 1 = k * ((k - 1) + 1) := (Nat.mul_add k (k - 1) 1).symm
  rw [Nat.mul_one] at h1
  have hsub : k - 1 + 1 = k := by omega
  rw [hsub] at h1
  rw [Nat.add_mul, Nat.one_mul]
  omega

theorem global_rerank_kernel : 12 * (12 - 1) + 2 * 12 = 13 * 12 := by
  rfl

#print axioms global_rerank_pair_step
#print axioms global_rerank_kernel
