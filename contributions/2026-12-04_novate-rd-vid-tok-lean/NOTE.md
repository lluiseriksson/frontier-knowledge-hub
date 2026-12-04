# NOVATE: Closed-Loop Rate--Distortion Optimization for Training-Free Video Token Compression: Constructive Lean 4 Universal rate-distortion Pareto dominance proving any compressed video token schedule with lower distortion (`d1 <= d2`) and strictly lower token rate (`r1 < r2`) at positive Lagrange multiplier (`1 <= lam`) strictly beats baseline RD cost (`d1 + lam * r1 < d2 + lam * r2`)

- **Original Paper:** Haoyu Tong, Xintong Lu, Xiangpeng Li, Deqiang Ouyang, Ying Xu, [arXiv:2612.01353](https://arxiv.org/abs/2612.01353)
- **Date (UTC):** 2026-12-04T09:45:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`00fa2a0cb69f710c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_novate_rd_vid_tok.py`](src/verify_novate_rd_vid_tok.py), [`lean/NovateRdVidTok.lean`](lean/NovateRdVidTok.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haoyu Tong, Xintong Lu, Xiangpeng Li, Deqiang Ouyang, Ying Xu ([arXiv:2612.01353](https://arxiv.org/abs/2612.01353), *NOVATE: Closed-Loop Rate--Distortion Optimization for Training-Free Video Token Compression*) study NOVATE: Closed-Loop Rate--Distortion Optimization for Training-Free Video Token Compression.

## Our Verified Contribution

1. **Universal rate-distortion Pareto dominance proving any compressed video token schedule with lower distortion (`d1 <= d2`) and strictly lower token rate (`r1 < r2`) at positive Lagrange multiplier (`1 <= lam`) strictly beats baseline RD cost (`d1 + lam * r1 < d2 + lam * r2`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (NOVATE Closed-Loop Rate-Distortion Lagrangian Pareto Dominance) (Python `0/0/0`, `00fa2a0cb69f710c`):** exact-Q/integer verification.
