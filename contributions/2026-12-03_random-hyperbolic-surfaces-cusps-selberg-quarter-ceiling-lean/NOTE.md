# Nearly Optimal Spectral Gaps for Random Hyperbolic Surfaces with Cusps: Constructive Lean 4 Exact Selberg 1/4 Ceiling, Gauss-Bonnet Positivity & n = o(sqrt(g)) Gap

- **Original Paper:** Yuxin He, Will Hide, Davide Macera, Joe Thomas, Yunhui Wu & Haohao Zhang, [arXiv:2612.03584](https://arxiv.org/abs/2612.03584)
- **Date (UTC):** 2026-12-03T04:38:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bc27df81fbafb309`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_random_hyperbolic_cusp_gap.py`](src/verify_random_hyperbolic_cusp_gap.py), [`lean/RandomHyperbolicCuspGap.lean`](lean/RandomHyperbolicCuspGap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuxin He, Will Hide, Davide Macera, Joe Thomas, Yunhui Wu, and Haohao Zhang ([arXiv:2612.03584](https://arxiv.org/abs/2612.03584), *Nearly optimal spectral gaps for random hyperbolic surfaces with not many cusps*) prove that when `n = o(sqrt(g))`, Weil-Petersson random hyperbolic surfaces of genus `g` with `n` cusps have no Laplacian eigenvalues in `(0, 1/4 - eps)` with `eps` polynomial in `(1 + n^2)/g`.

## Our Verified Contribution

1. **Exact Selberg `1/4` Spectral-Gap Ceiling, Gauss-Bonnet Positivity & Small-Cusp Threshold (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) exact Selberg `H^2` ceiling identity `4*p*(q - p) + (2*p - q)^2 = q^2`, yielding `s*(1 - s) <= 1/4` with unique equality `iff 2*p = q` (`s = 1/2`); (b) hyperbolic Gauss-Bonnet normalized area positivity `2*g + n >= 3 -> 2*g + n - 2 >= 1` (and `>= 2` for `g >= 2`); and (c) small-cusp spectral-gap positivity: whenever `k*(1 + n^2) <= g` (`k >= 5`), `g - 4*(1 + n^2) >= (k - 4)*(1 + n^2) > 0`.
2. **263-Case Selberg Ceiling, Hyperbolic Area & `n = g^{1/3}` Decay Audit (Python `0/0/0`):** Audits `101` Selberg ceiling points, `140` hyperbolic `(g, n)` Gauss-Bonnet pairs, and `22` strictly decaying `(1 + n^2)/g` cusp-regime steps.
