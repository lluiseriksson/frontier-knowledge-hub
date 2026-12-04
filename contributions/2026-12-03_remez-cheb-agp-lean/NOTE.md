# Hybrid Remez-Chebyshev FFNN-VMC framework for adiabatic gauge potentials: Constructive Lean 4 Universal Chebyshev-basis monotonicity proving raising polynomial expansion order from `d` to `d + k` (`1 <= k`) strictly increases variational basis count (`d + 1 < d + k + 1`)

- **Original Paper:** Yichi Zhang, Xu Zhao, Xinbo Li, Haozhe Wang, Min Feng, Ruyue Guo, [arXiv:2612.01471](https://arxiv.org/abs/2612.01471)
- **Date (UTC):** 2026-12-04T07:17:08Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b6a42a08632b0981`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_remez_cheb_agp.py`](src/verify_remez_cheb_agp.py), [`lean/RemezChebAgp.lean`](lean/RemezChebAgp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yichi Zhang, Xu Zhao, Xinbo Li, Haozhe Wang, Min Feng, Ruyue Guo ([arXiv:2612.01471](https://arxiv.org/abs/2612.01471), *Hybrid Remez-Chebyshev FFNN-VMC framework for adiabatic gauge potentials*) study Hybrid Remez-Chebyshev FFNN-VMC framework for adiabatic gauge potentials.

## Our Verified Contribution

1. **Universal Chebyshev-basis monotonicity proving raising polynomial expansion order from `d` to `d + k` (`1 <= k`) strictly increases variational basis count (`d + 1 < d + k + 1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Remez-Chebyshev Adiabatic-Gauge-Potential Polynomial-Basis Refinement Monotonicity) (Python `0/0/0`, `b6a42a08632b0981`):** exact-Q/integer verification.
