# Learning to Write Contextualized Visual Memories for Personal AI Agents (`arXiv:2612.15489`)

- **Cycle:** `#3358` | **Contrib:** `#25943` | **Sweep:** `#28929`
- **Opportunity ID:** `OPP-2026-12-10-28834`
- **Domain:** `Computer Vision and Pattern Recognition (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_pix2mem_visual_memories.py`](./verify_pix2mem_visual_memories.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=daeb586bcf27bde16f251e50f165bca77115094bd8d51d824dfd2d14f8a747e1`
- **Lean 4.36.0 Module:** [`Pix2MemVisualMemories.lean`](./Pix2MemVisualMemories.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies dual memory-visual convex reward sandwich min(s_mem, s_vis) <= r_i <= max(s_mem, s_vis), GRPO group-relative advantage zero-sum normalization sum_i (r_i - mean) = 0, and PPO clipped surrogate upper envelope.

- Verified 3 exact-Q RL visual-memory suites confirming convex dual-reward bounds, GRPO advantage zero-sum centering, and clipped surrogate domination
- Formalized 20 Init-only Lean 4.36.0 theorems including dual_reward_convex_lower, dual_reward_convex_upper, and grpo_centering_zero_sum_pair (ALL_ZERO_BAD)
