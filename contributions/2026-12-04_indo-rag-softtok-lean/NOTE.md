# Training-Free Improvement with Translation-Instruction Soft-Token Injection for Indonesian Retrieval Augmented Generation: Constructive Lean 4 Universal Soft-Token Prefix Feasibility proving prepending `kSoft` continuous instruction vectors to `nCtx` retrieved Indonesian RAG tokens inside context limit `kSoft + nCtx <= nMax` preserves exact headroom `(nMax - (kSoft + nCtx)) + kSoft + nCtx = nMax`

- **Original Paper:** Tjeng Wawan Cenggoro, Ganjar Widiatmansyah, Evan Purnama, [arXiv:2612.05132](https://arxiv.org/abs/2612.05132)
- **Date (UTC):** 2026-12-04T19:00:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`451fe7ffc26da3d1`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_indo_rag_softtok.py`](src/verify_indo_rag_softtok.py), [`lean/IndoRagSofttok.lean`](lean/IndoRagSofttok.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tjeng Wawan Cenggoro, Ganjar Widiatmansyah, Evan Purnama ([arXiv:2612.05132](https://arxiv.org/abs/2612.05132), *Training-Free Improvement with Translation-Instruction Soft-Token Injection for Indonesian Retrieval Augmented Generation*) study Training-Free Improvement with Translation-Instruction Soft-Token Injection for Indonesian Retrieval Augmented Generation.

## Our Verified Contribution

1. **Universal Soft-Token Prefix Feasibility proving prepending `kSoft` continuous instruction vectors to `nCtx` retrieved Indonesian RAG tokens inside context limit `kSoft + nCtx <= nMax` preserves exact headroom `(nMax - (kSoft + nCtx)) + kSoft + nCtx = nMax` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Indonesian RAG Translation-Instruction Soft-Token Context Budget Bound) (Python `0/0/0`, `451fe7ffc26da3d1`):** exact-Q/integer verification.
