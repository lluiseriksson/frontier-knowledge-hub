# Is the Geometric Trinity of Gravity a Genuine Case of Underdetermination?: Constructive Lean 4 Verification

- **Original Paper:** Ruward A. Mulder, [arXiv:2612.00089](https://arxiv.org/abs/2612.00089)
- **Date (UTC):** 2026-12-04T04:50:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`73e743aba631ca81`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_geom_trinity_grav.py`](src/verify_geom_trinity_grav.py), [`lean/GeomTrinityGrav.lean`](lean/GeomTrinityGrav.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruward A. Mulder ([2612.00089](https://arxiv.org/abs/2612.00089), *Is the Geometric Trinity of Gravity a Genuine Case of Underdetermination?*) analyze equivalence and underdetermination across curvature (GR), torsion (TEGR), and nonmetricity (STEGR) formulations of gravity.

## Our Verified Contribution

1. **Universal metric-affine trinity identity proving whenever curvature `R`, torsion `T`, and nonmetricity `Q` scalars satisfy `R = -T + Bt` and `R = -Q + Bq`, the TEGR-vs-STEGR bulk difference equals the exact boundary divergence difference (`T - Q = Bt - Bq`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q/Integer Audit (Python `0/0/0`, `73e743aba631ca81`):** zero-float independent verification.
