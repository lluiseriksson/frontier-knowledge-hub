# GeoDYN: 4D Geometry-Grounded Video Diffusion for Dynamic View Synthesis: Constructive Lean 4 Universal novel-view visibility partition proving `o <= T` geometry-warped observed pixels leave exact `T - o` unobserved holes for diffusion synthesis (`o + (T - o) = T`), vanishing IFF full target visibility holds (`o = T`)

- **Original Paper:** Minjun Kang, Inkyu Shin, Myungchul Kim, Seungho Han, In So Kweon, Kuk-Jin Yoon, [arXiv:2612.03356](https://arxiv.org/abs/2612.03356)
- **Date (UTC):** 2026-12-04T04:51:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5eb07789237285e6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_geodyn_4d_holes.py`](src/verify_geodyn_4d_holes.py), [`lean/Geodyn4dHoles.lean`](lean/Geodyn4dHoles.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Minjun Kang, Inkyu Shin, Myungchul Kim, Seungho Han, In So Kweon, Kuk-Jin Yoon ([arXiv:2612.03356](https://arxiv.org/abs/2612.03356), *GeoDYN: 4D Geometry-Grounded Video Diffusion for Dynamic View Synthesis*) study GeoDYN: 4D Geometry-Grounded Video Diffusion for Dynamic View Synthesis.

## Our Verified Contribution

1. **Universal novel-view visibility partition proving `o <= T` geometry-warped observed pixels leave exact `T - o` unobserved holes for diffusion synthesis (`o + (T - o) = T`), vanishing IFF full target visibility holds (`o = T`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GeoDYN 4D Dynamic Novel-View Observed-Surface & Hole-Inpainting Partition) (Python `0/0/0`, `5eb07789237285e6`):** exact-Q/integer verification.
