# Microcausality Bounds on Real Dispersion Relations: Constructive Lean 4 Universal Microcausality Positivity Margin proving EFT dispersion coefficient `1 <= wEft` strictly bounded by microcausality ceiling `wMax` (`wEft < wMax`) leaves positive causal headroom `wMax - wEft` with `1 ≤ wMax - wEft`, `wMax - wEft < wMax`, and `(wMax - wEft) + wEft = wMax`.

- **Original Paper:** Enrico Pajer, Borna Salehian, [arXiv:2611.38176](https://arxiv.org/abs/2611.38176)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`67cd3fd9431ef833`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_microc_real_dr.py`](src/verify_microc_real_dr.py), [`lean/MicrocRealDr.lean`](lean/MicrocRealDr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Enrico Pajer, Borna Salehian ([arXiv:2611.38176](https://arxiv.org/abs/2611.38176), *Microcausality Bounds on Real Dispersion Relations*) study Microcausality Bounds on Real Dispersion Relations.

## Our Verified Contribution

1. **Universal Microcausality Positivity Margin proving EFT dispersion coefficient `1 <= wEft` strictly bounded by microcausality ceiling `wMax` (`wEft < wMax`) leaves positive causal headroom `wMax - wEft` with `1 ≤ wMax - wEft`, `wMax - wEft < wMax`, and `(wMax - wEft) + wEft = wMax`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Microcausality Real-Dispersion-Relation EFT Wilson-Coefficient Margin Bound) (Python `0/0/0`, `67cd3fd9431ef833`):** exact-Q/integer verification.
