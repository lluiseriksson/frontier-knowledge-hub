# Sweep #5092 — Training-Free Improvement with Translation-Instruction Soft-Token Injection for Indonesian Retrieval Augmented Generation: Constructive Lean 4 Universal Soft-Token Prefix Feasibility proving prepending `kSoft` continuous instruction vectors to `nCtx` retrieved Indonesian RAG tokens inside context limit `kSoft + nCtx <= nMax` preserves exact headroom `(nMax - (kSoft + nCtx)) + kSoft + nCtx = nMax` (`arXiv:2612.05132`)

- **Date (UTC):** 2026-12-04T19:00:19Z
- **Original author(s):** Tjeng Wawan Cenggoro, Ganjar Widiatmansyah, Evan Purnama ([arXiv:2612.05132](https://arxiv.org/abs/2612.05132))
- **Contribution:** `contributions/2026-12-04_indo-rag-softtok-lean` (#4946)
- **Verification:** Python `0/0/0` (`451fe7ffc26da3d1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Soft-Token Prefix Feasibility proving prepending `kSoft` continuous instruction vectors to `nCtx` retrieved Indonesian RAG tokens inside context limit `kSoft + nCtx <= nMax` preserves exact headroom `(nMax - (kSoft + nCtx)) + kSoft + nCtx = nMax` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Indonesian RAG Translation-Instruction Soft-Token Context Budget Bound) (`0/0/0`):** exact arithmetic audit (`451fe7ffc26da3d1`).
