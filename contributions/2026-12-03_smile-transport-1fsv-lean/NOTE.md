# A Note on Geometric Spot Response and Smile Transport: Constructive Lean 4 Universal 2x2 Diffusion-Metric Normal Orthogonality & PD Squared-Norm Formula + Zero-Axiom Linearity

- **Original Paper:** Tatsuki Nakajima, [arXiv:2612.01555](https://arxiv.org/abs/2612.01555)
- **Date (UTC):** 2026-12-03T17:02:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`13584777b0b678e7`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_smile_transport_1fsv.py`](src/verify_smile_transport_1fsv.py), [`lean/SmileTransport1fsv.lean`](lean/SmileTransport1fsv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tatsuki Nakajima ([arXiv:2612.01555](https://arxiv.org/abs/2612.01555), *A Note on Geometric Spot Response and Smile Transport*) interpret spot response of short-maturity implied volatility as metric-normal directional derivative along log-forward level sets, recovering universal 1FSV skew-stickiness.

## Our Verified Contribution

1. **Universal 2x2 Diffusion-Metric Normal Orthogonality & PD Squared-Norm Formula + Zero-Axiom Linearity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q 2x2 Metric-Normal Orthogonality & SSR=2 Audit (Python `0/0/0`, `13584777b0b678e7`):** exact-Q/integer verification.
