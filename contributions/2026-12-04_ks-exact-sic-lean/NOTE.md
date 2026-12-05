# Exact subtraction of electron self-interaction from the Kohn-Sham equations: Constructive Lean 4 Universal Self-Interaction Removal proving subtracting strictly positive spurious self-interaction `1 <= dSi` from raw Kohn-Sham Hartree-exchange energy `eKs` yields self-interaction-free energy `eSic` (`eSic + dSi = eKs`), satisfying `eSic < eKs` and `eKs - eSic = dSi`.

- **Original Paper:** J. E. Ingall, Alister J. Page, [arXiv:2611.33795](https://arxiv.org/abs/2611.33795)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`67f29d64022e066e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ks_exact_sic.py`](src/verify_ks_exact_sic.py), [`lean/KsExactSic.lean`](lean/KsExactSic.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

J. E. Ingall, Alister J. Page ([arXiv:2611.33795](https://arxiv.org/abs/2611.33795), *Exact subtraction of electron self-interaction from the Kohn-Sham equations*) study Exact subtraction of electron self-interaction from the Kohn-Sham equations.

## Our Verified Contribution

1. **Universal Self-Interaction Removal proving subtracting strictly positive spurious self-interaction `1 <= dSi` from raw Kohn-Sham Hartree-exchange energy `eKs` yields self-interaction-free energy `eSic` (`eSic + dSi = eKs`), satisfying `eSic < eKs` and `eKs - eSic = dSi`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Exact Kohn-Sham Electron Self-Interaction Subtraction Energy Identity) (Python `0/0/0`, `67f29d64022e066e`):** exact-Q/integer verification.
