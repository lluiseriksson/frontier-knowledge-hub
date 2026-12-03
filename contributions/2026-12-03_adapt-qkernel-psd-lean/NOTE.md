# Adaptive Quantum Kernels for Small-Data Classification: Constructive Lean 4 Universal 2x2 Fidelity-Kernel Gram PSD & Strict Positive-Definiteness Under Ridge Regularization

- **Original Paper:** Dario Melegari, Alessandro Verri, Paolo Solinas, [arXiv:2612.02666](https://arxiv.org/abs/2612.02666)
- **Date (UTC):** 2026-12-03T21:00:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d78d53478487348c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_adapt_qkernel_psd.py`](src/verify_adapt_qkernel_psd.py), [`lean/AdaptQkernelPsd.lean`](lean/AdaptQkernelPsd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dario Melegari, Alessandro Verri, Paolo Solinas ([arXiv:2612.02666](https://arxiv.org/abs/2612.02666), *Adaptive Quantum Kernels for Small-Data Classification*) propose two-stage adaptive quantum kernels with cross-validated circuit depth and regularization for small-data classification.

## Our Verified Contribution

1. **Universal 2x2 Fidelity-Kernel Gram PSD & Strict Positive-Definiteness Under Ridge Regularization (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Feature-State 4x4 Fidelity Gram Audit (Python `0/0/0`, `d78d53478487348c`):** exact-Q/integer verification.
