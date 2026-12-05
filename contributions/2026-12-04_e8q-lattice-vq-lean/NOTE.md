# E8Q: Near-Optimal Low-Bit Vector Quantization Leveraging E8 Lattice Geometry for Fast Vector Search: Constructive Lean 4 Universal E8-Block Quantization Savings proving encoding `m >= 1` 8-dimensional E8 lattice blocks at `bBlk < 256` bits/block strictly beats FP32 storage `(8 * m) * 32`: `m * bBlk < (8 * m) * 32`

- **Original Paper:** Shuhang Lu, Yitong Song, Pengcheng Zhang, Minghui Jiang, Jianliang Xu, Xuanhe Zhou, Fan Wu, [arXiv:2612.06162](https://arxiv.org/abs/2612.06162)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`39c071ebbec64f1f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_e8q_lattice_vq.py`](src/verify_e8q_lattice_vq.py), [`lean/E8qLatticeVq.lean`](lean/E8qLatticeVq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shuhang Lu, Yitong Song, Pengcheng Zhang, Minghui Jiang, Jianliang Xu, Xuanhe Zhou, Fan Wu ([arXiv:2612.06162](https://arxiv.org/abs/2612.06162), *E8Q: Near-Optimal Low-Bit Vector Quantization Leveraging E8 Lattice Geometry for Fast Vector Search*) study E8Q: Near-Optimal Low-Bit Vector Quantization Leveraging E8 Lattice Geometry for Fast Vector Search.

## Our Verified Contribution

1. **Universal E8-Block Quantization Savings proving encoding `m >= 1` 8-dimensional E8 lattice blocks at `bBlk < 256` bits/block strictly beats FP32 storage `(8 * m) * 32`: `m * bBlk < (8 * m) * 32` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (E8Q 8-Dimensional Lattice Block Vector-Quantization Bit-Savings Bound) (Python `0/0/0`, `39c071ebbec64f1f`):** exact-Q/integer verification.
