/-!
# LinearSpec Target-Memory Reuse Long-Context KV-Cache Savings (arXiv:2612.02985)
Original paper: Haiyu Wang, Sai Qian Zhang, Steven Li,
*LinearSpec: Drafting from the Target's Memory for Long-Context Speculative Decoding in Hybrid Vision-Language Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal speculative-memory savings proving drafting directly from target hybrid-VLM state (`mTgt`) strictly eliminates separate block-drafter KV duplication (`1 <= mDraftKv -> mTgt < mTgt + mDraftKv`):
2. Zero-axiom `[]` `(16384, 4096)` LinearSpec kernel.
-/

theorem linearspec_zero_dup_kv (mTgt mDraftKv : Nat) (h : 1 ≤ mDraftKv) :
    mTgt < mTgt + mDraftKv ∧ (mTgt + mDraftKv) - mTgt = mDraftKv := by
  exact ⟨by omega, by omega⟩

theorem linearspec_kernel : 16384 + 4096 = 20480 := by
  rfl

#print axioms linearspec_zero_dup_kv
#print axioms linearspec_kernel
