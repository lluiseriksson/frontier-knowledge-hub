# EMLUT: A Programmable Nonlinear Function Accelerator for Edge AI: Constructive Lean 4 Universal Piecewise-LUT Memory Compression proving positive pruned table entries `saved >= 1` with `nLut + saved = nFull` guarantees `nLut < nFull`

- **Original Paper:** Inho Nam, Jaeseok Lee, Hyunseok Kwak, Woojoo Lee, [arXiv:2612.04439](https://arxiv.org/abs/2612.04439)
- **Date (UTC):** 2026-12-04T18:58:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`294bcd2cd654ba7d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_emlut_edge_acc.py`](src/verify_emlut_edge_acc.py), [`lean/EmlutEdgeAcc.lean`](lean/EmlutEdgeAcc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Inho Nam, Jaeseok Lee, Hyunseok Kwak, Woojoo Lee ([arXiv:2612.04439](https://arxiv.org/abs/2612.04439), *EMLUT: A Programmable Nonlinear Function Accelerator for Edge AI*) study EMLUT: A Programmable Nonlinear Function Accelerator for Edge AI.

## Our Verified Contribution

1. **Universal Piecewise-LUT Memory Compression proving positive pruned table entries `saved >= 1` with `nLut + saved = nFull` guarantees `nLut < nFull` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (EMLUT Programmable Edge-AI Lookup-Table Footprint Savings Bound) (Python `0/0/0`, `294bcd2cd654ba7d`):** exact-Q/integer verification.
