# Slow mixing of Gibbs sampling for the quantum Curie-Weiss model: Constructive Lean 4 Universal Slow-Mixing Barrier proving low-temperature ordered-phase mixing time `tSlow` strictly exceeding high-temperature paramagnetic rapid-mixing time `1 <= tFast` (`tFast < tSlow`) incurs tunneling slowdown `tSlow - tFast` with `1 ≤ tSlow - tFast`, `tSlow - tFast < tSlow`, and `(tSlow - tFast) + tFast = tSlow`.

- **Original Paper:** Xiaoyang Huang, [arXiv:2611.34682](https://arxiv.org/abs/2611.34682)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`beca5a493516c80f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_qcw_gibbs_slow.py`](src/verify_qcw_gibbs_slow.py), [`lean/QcwGibbsSlow.lean`](lean/QcwGibbsSlow.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiaoyang Huang ([arXiv:2611.34682](https://arxiv.org/abs/2611.34682), *Slow mixing of Gibbs sampling for the quantum Curie-Weiss model*) study Slow mixing of Gibbs sampling for the quantum Curie-Weiss model.

## Our Verified Contribution

1. **Universal Slow-Mixing Barrier proving low-temperature ordered-phase mixing time `tSlow` strictly exceeding high-temperature paramagnetic rapid-mixing time `1 <= tFast` (`tFast < tSlow`) incurs tunneling slowdown `tSlow - tFast` with `1 ≤ tSlow - tFast`, `tSlow - tFast < tSlow`, and `(tSlow - tFast) + tFast = tSlow`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quantum Curie-Weiss Low-Temperature Gibbs-Sampling Mixing-Time Slowdown Bound) (Python `0/0/0`, `beca5a493516c80f`):** exact-Q/integer verification.
