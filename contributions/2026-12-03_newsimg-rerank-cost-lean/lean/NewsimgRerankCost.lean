/-!
# Cross-Modal News Image Retrieve-Then-Rerank Compute Dominance (arXiv:2612.03476)
Original paper: Damianos Galanopoulos, Andreas Goulas, Vasileios Mezaris,
*Cross-modal Image Recommendation for News Articles by Multimodal Foundation Models-based Retrieval-Reranking*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal two-stage reranking dominance proving bi-encoder retrieval + top-`k` VLM reranking (`n*cBi + k*cVlm`) beats full-corpus VLM scoring (`n*cVlm`) IFF `n*cBi < (n - k)*cVlm` (for `k <= n`):
2. Zero-axiom `[]` 50k-corpus NewsImages reranking kernel.
-/

theorem newsimg_rerank_beats_full_iff (n k cBi cVlm : Nat) (hkn : k ≤ n) :
    n * cBi + k * cVlm < n * cVlm ↔ n * cBi < (n - k) * cVlm := by
  have h1 : k * cVlm + (n - k) * cVlm = n * cVlm := by
    rw [← Nat.add_mul]
    have hs : k + (n - k) = n := by omega
    rw [hs]
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem newsimg_kernel : 50000 * 1 + 50 * 100 < 50000 * 100 := by
  decide

#print axioms newsimg_rerank_beats_full_iff
#print axioms newsimg_kernel
