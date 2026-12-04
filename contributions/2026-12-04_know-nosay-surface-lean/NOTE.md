# Knowing Without Saying: How Contextual Evidence Survives but Fails to Surface in Transformers: Constructive Lean 4 Universal latent-to-surface gap proving whenever surfaced output accuracy strictly trails internally encoded evidence (`nSurf < nLat`), unexpressed internal knowledge `nLat - nSurf` is strictly positive (`1 <= nLat - nSurf` and `nSurf + (nLat - nSurf) = nLat`)

- **Original Paper:** Ruochen Jin, Tianyu Pang, Chenxi Lin, Lei Hsiung, Jun Jie Ou Yang, Tao Wen, [arXiv:2612.00761](https://arxiv.org/abs/2612.00761)
- **Date (UTC):** 2026-12-04T12:05:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3814e06c52108822`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_know_nosay_surface.py`](src/verify_know_nosay_surface.py), [`lean/KnowNosaySurface.lean`](lean/KnowNosaySurface.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ruochen Jin, Tianyu Pang, Chenxi Lin, Lei Hsiung, Jun Jie Ou Yang, Tao Wen ([arXiv:2612.00761](https://arxiv.org/abs/2612.00761), *Knowing Without Saying: How Contextual Evidence Survives but Fails to Surface in Transformers*) study Knowing Without Saying: How Contextual Evidence Survives but Fails to Surface in Transformers.

## Our Verified Contribution

1. **Universal latent-to-surface gap proving whenever surfaced output accuracy strictly trails internally encoded evidence (`nSurf < nLat`), unexpressed internal knowledge `nLat - nSurf` is strictly positive (`1 <= nLat - nSurf` and `nSurf + (nLat - nSurf) = nLat`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Transformer Contextual-Evidence Surfacing Deficit Bound) (Python `0/0/0`, `3814e06c52108822`):** exact-Q/integer verification.
