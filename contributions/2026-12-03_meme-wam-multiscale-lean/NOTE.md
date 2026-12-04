# MemE-WAM: Memory-Efficient World Action Models with Multiscale Context and Latent Transition Supervision: Constructive Lean 4 Universal multiscale context budget identity proving that when recent fine tokens `f` plus compressed coarse tokens `c` satisfy `f + c <= H`, exact compute savings equal `H - (f + c)` with `f + c + (H - (f + c)) = H`

- **Original Paper:** Mingxin Wang, Enyi Wang, Yikun Wang, Haoning Wu, Chuxi Xu, Bowen Jing, [arXiv:2612.03426](https://arxiv.org/abs/2612.03426)
- **Date (UTC):** 2026-12-04T02:34:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fb77e50348878f66`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_meme_wam_multiscale.py`](src/verify_meme_wam_multiscale.py), [`lean/MemeWamMultiscale.lean`](lean/MemeWamMultiscale.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mingxin Wang, Enyi Wang, Yikun Wang, Haoning Wu, Chuxi Xu, Bowen Jing ([arXiv:2612.03426](https://arxiv.org/abs/2612.03426), *MemE-WAM: Memory-Efficient World Action Models with Multiscale Context and Latent Transition Supervision*) study MemE-WAM: Memory-Efficient World Action Models with Multiscale Context and Latent Transition Supervision.

## Our Verified Contribution

1. **Universal multiscale context budget identity proving that when recent fine tokens `f` plus compressed coarse tokens `c` satisfy `f + c <= H`, exact compute savings equal `H - (f + c)` with `f + c + (H - (f + c)) = H` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MemE-WAM Multiscale Fine-plus-Coarse History Token Budget Bound) (Python `0/0/0`, `fb77e50348878f66`):** exact-Q/integer verification.
