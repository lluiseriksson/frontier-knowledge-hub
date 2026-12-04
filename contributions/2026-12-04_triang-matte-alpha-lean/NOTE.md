# Synthetic Triangulation Matting for Translucent Color-Key Assets: Constructive Lean 4 Universal Porter-Duff convex-weight conservation proving foreground opacity `alpha <= A` splits unit opacity exactly into foreground matte and background transmittance (`alpha + (A - alpha) = A`)

- **Original Paper:** Muting Wang, Yicheng Xu, Jiayin Chen, [arXiv:2612.02063](https://arxiv.org/abs/2612.02063)
- **Date (UTC):** 2026-12-04T09:44:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`78d22036d7183458`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_triang_matte_alpha.py`](src/verify_triang_matte_alpha.py), [`lean/TriangMatteAlpha.lean`](lean/TriangMatteAlpha.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Muting Wang, Yicheng Xu, Jiayin Chen ([arXiv:2612.02063](https://arxiv.org/abs/2612.02063), *Synthetic Triangulation Matting for Translucent Color-Key Assets*) study Synthetic Triangulation Matting for Translucent Color-Key Assets.

## Our Verified Contribution

1. **Universal Porter-Duff convex-weight conservation proving foreground opacity `alpha <= A` splits unit opacity exactly into foreground matte and background transmittance (`alpha + (A - alpha) = A`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Synthetic Triangulation-Matting Translucent Alpha-Compositing Partition) (Python `0/0/0`, `78d22036d7183458`):** exact-Q/integer verification.
