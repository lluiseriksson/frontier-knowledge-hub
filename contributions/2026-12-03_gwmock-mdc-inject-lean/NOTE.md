# gwmock: A composable Python ecosystem for gravitational-wave mock data challenges: Constructive Lean 4 Universal MDC strain-injection subtraction identity proving subtracting a recovered waveform `h_rec` from synthetic detector data `n + h_inj` yields `n + (h_inj - h_rec)`, recovering pure detector noise `n` IFF `h_rec = h_inj`

- **Original Paper:** Isaac C. F. Wong, Francesco Cireddu, Robin Chan, Hanna Stróżyk, Justin Janquart, [arXiv:2612.01348](https://arxiv.org/abs/2612.01348)
- **Date (UTC):** 2026-12-04T04:50:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ee2f1d4f714ce673`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gwmock_mdc_inject.py`](src/verify_gwmock_mdc_inject.py), [`lean/GwmockMdcInject.lean`](lean/GwmockMdcInject.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Isaac C. F. Wong, Francesco Cireddu, Robin Chan, Hanna Stróżyk, Justin Janquart ([arXiv:2612.01348](https://arxiv.org/abs/2612.01348), *gwmock: A composable Python ecosystem for gravitational-wave mock data challenges*) study gwmock: A composable Python ecosystem for gravitational-wave mock data challenges.

## Our Verified Contribution

1. **Universal MDC strain-injection subtraction identity proving subtracting a recovered waveform `h_rec` from synthetic detector data `n + h_inj` yields `n + (h_inj - h_rec)`, recovering pure detector noise `n` IFF `h_rec = h_inj` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (gwmock Gravitational-Wave Mock Data Challenge Injection-Residual Identity) (Python `0/0/0`, `ee2f1d4f714ce673`):** exact-Q/integer verification.
