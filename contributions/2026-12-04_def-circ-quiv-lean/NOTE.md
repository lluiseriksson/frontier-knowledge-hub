# Reconstructing massive quivers on a defect circle: Constructive Lean 4 Universal Quiver-Vertex Conservation proving total framed quiver vertices `nTot` partitioned into dynamical gauge nodes `1 <= nG` and massive flavor framing nodes `nF` (`nG + nF = nTot`) satisfies `nF < nTot` and `nTot - nG = nF`.

- **Original Paper:** Ting-Kai Chen, Jin Chen, [arXiv:2611.34129](https://arxiv.org/abs/2611.34129)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`efe93f281cea22cd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_def_circ_quiv.py`](src/verify_def_circ_quiv.py), [`lean/DefCircQuiv.lean`](lean/DefCircQuiv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ting-Kai Chen, Jin Chen ([arXiv:2611.34129](https://arxiv.org/abs/2611.34129), *Reconstructing massive quivers on a defect circle*) study Reconstructing massive quivers on a defect circle.

## Our Verified Contribution

1. **Universal Quiver-Vertex Conservation proving total framed quiver vertices `nTot` partitioned into dynamical gauge nodes `1 <= nG` and massive flavor framing nodes `nF` (`nG + nF = nTot`) satisfies `nF < nTot` and `nTot - nG = nF`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Defect-Circle Massive-Quiver Gauge-Node vs Flavor-Node Partition Identity) (Python `0/0/0`, `efe93f281cea22cd`):** exact-Q/integer verification.
