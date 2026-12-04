# Consensus matching decoder for quantum low-density parity-check codes under circuit-level noise: Constructive Lean 4 Universal hyperedge-degree obstruction equivalence proving a circuit-level QLDPC fault flipping `w` detectors exceeds pairwise MWPM graph-edge capacity `2` (`2 < w`) IFF its hyperedge excess `1 <= w - 2` (equivalently `3 <= w`)

- **Original Paper:** Seok-Hyung Lee, Jonghyun Lee, Jinyoung Ha, Byungkyu Ahn, [arXiv:2612.01535](https://arxiv.org/abs/2612.01535)
- **Date (UTC):** 2026-12-04T04:50:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7441050f5f59da3f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qldpc_cons_match.py`](src/verify_qldpc_cons_match.py), [`lean/QldpcConsMatch.lean`](lean/QldpcConsMatch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Seok-Hyung Lee, Jonghyun Lee, Jinyoung Ha, Byungkyu Ahn ([arXiv:2612.01535](https://arxiv.org/abs/2612.01535), *Consensus matching decoder for quantum low-density parity-check codes under circuit-level noise*) study Consensus matching decoder for quantum low-density parity-check codes under circuit-level noise.

## Our Verified Contribution

1. **Universal hyperedge-degree obstruction equivalence proving a circuit-level QLDPC fault flipping `w` detectors exceeds pairwise MWPM graph-edge capacity `2` (`2 < w`) IFF its hyperedge excess `1 <= w - 2` (equivalently `3 <= w`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantum LDPC Circuit-Level Hyperedge Fault-Degree Non-Decomposability Bound) (Python `0/0/0`, `7441050f5f59da3f`):** exact-Q/integer verification.
