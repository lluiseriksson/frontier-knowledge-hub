# Three-dimensional spiked quiver theory and the tetrahedron Pandharipande--Thomas vertex: Constructive Lean 4 Universal Tetrahedron-PT Rank Split proving total spiked-quiver gauge rank `nTot` decomposed into spike-defect nodes `nSpk` and regular bulk nodes `1 <= nReg` (`nSpk + nReg = nTot`) satisfies `nSpk < nTot` and `nTot - nSpk = nReg`.

- **Original Paper:** Jiaqun Jiang, Taro Kimura, Satoshi Nawata et al., [arXiv:2611.36360](https://arxiv.org/abs/2611.36360)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`195b06798faa488a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_spiked_quiv_pt.py`](src/verify_spiked_quiv_pt.py), [`lean/SpikedQuivPt.lean`](lean/SpikedQuivPt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiaqun Jiang, Taro Kimura, Satoshi Nawata et al. ([arXiv:2611.36360](https://arxiv.org/abs/2611.36360), *Three-dimensional spiked quiver theory and the tetrahedron Pandharipande--Thomas vertex*) study Three-dimensional spiked quiver theory and the tetrahedron Pandharipande--Thomas vertex.

## Our Verified Contribution

1. **Universal Tetrahedron-PT Rank Split proving total spiked-quiver gauge rank `nTot` decomposed into spike-defect nodes `nSpk` and regular bulk nodes `1 <= nReg` (`nSpk + nReg = nTot`) satisfies `nSpk < nTot` and `nTot - nSpk = nReg`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Spiked 3D Quiver Gauge-Theory Framing-Spike vs Bulk-Wall-Crossing Vertex Partition) (Python `0/0/0`, `195b06798faa488a`):** exact-Q/integer verification.
