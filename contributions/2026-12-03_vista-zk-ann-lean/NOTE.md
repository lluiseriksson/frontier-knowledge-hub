# VISTA: Verifiable Index Synthesis for Trusted ANN: Constructive Lean 4 Universal verifiable-index completeness theorem (`Nidx ≤ Nraw`)

- **Original Paper:** Zipeng Qiu, Chenyue Li, Fengmei Jin, Binhang Yuan, [arXiv:2612.03847](https://arxiv.org/abs/2612.03847)
- **Date (UTC):** 2026-12-04T02:33:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2d600b2da14ec0ac`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vista_zk_ann.py`](src/verify_vista_zk_ann.py), [`lean/VistaZkAnn.lean`](lean/VistaZkAnn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zipeng Qiu, Chenyue Li, Fengmei Jin, Binhang Yuan ([arXiv:2612.03847](https://arxiv.org/abs/2612.03847), *VISTA: Verifiable Index Synthesis for Trusted ANN*) study VISTA: Verifiable Index Synthesis for Trusted ANN.

## Our Verified Contribution

1. **Universal verifiable-index completeness theorem (`Nidx ≤ Nraw`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`VISTA` Verifiable Index Synthesis for Trusted `ANN`: Zero-Omission Completeness) (Python `0/0/0`, `2d600b2da14ec0ac`):** exact-Q/integer verification.
