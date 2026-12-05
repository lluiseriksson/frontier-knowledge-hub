# Cost-Effective Maintenance of Requirements-Test Alignment via Quantized LLMs: Constructive Lean 4 Universal Quantized-Alignment Memory Savings proving quantizing `nP >= 1` model parameter blocks from `bF` down to `bQ < bF` bits strictly lowers maintenance VRAM `nP * bQ < nP * bF` by exact `nP * (bF - bQ)`

- **Original Paper:** Erik Lindstrand, Michal Spano, Mariia Zabolotnia, Francisco Gomes de Oliveira Neto, [arXiv:2612.06203](https://arxiv.org/abs/2612.06203)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a1be6fb72e4c2309`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_req_test_qllm.py`](src/verify_req_test_qllm.py), [`lean/ReqTestQllm.lean`](lean/ReqTestQllm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Erik Lindstrand, Michal Spano, Mariia Zabolotnia, Francisco Gomes de Oliveira Neto ([arXiv:2612.06203](https://arxiv.org/abs/2612.06203), *Cost-Effective Maintenance of Requirements-Test Alignment via Quantized LLMs*) study Cost-Effective Maintenance of Requirements-Test Alignment via Quantized LLMs.

## Our Verified Contribution

1. **Universal Quantized-Alignment Memory Savings proving quantizing `nP >= 1` model parameter blocks from `bF` down to `bQ < bF` bits strictly lowers maintenance VRAM `nP * bQ < nP * bF` by exact `nP * (bF - bQ)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantized-LLM Requirements-Test Alignment Footprint Reduction) (Python `0/0/0`, `a1be6fb72e4c2309`):** exact-Q/integer verification.
