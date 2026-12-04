# Finite-Domain Positron Transport in Type Ia Supernova Ejecta: Constructive Lean 4 Universal ejecta-energy conservation proving under `eTrap + eEsc = eTot`, zero positron escape (`eEsc = 0`) holds IFF 100% of radioactive-decay positron kinetic energy deposits locally (`eTrap = eTot`)

- **Original Paper:** Ronaldo V. Lobato, N. G. Kelkar, Diego F. Rojas-Gamboa, Diego F. Hernandez Porras, M. Nowakowski, [arXiv:2612.01563](https://arxiv.org/abs/2612.01563)
- **Date (UTC):** 2026-12-04T07:17:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e117b27f28a0ae37`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sn1a_positron.py`](src/verify_sn1a_positron.py), [`lean/Sn1aPositron.lean`](lean/Sn1aPositron.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ronaldo V. Lobato, N. G. Kelkar, Diego F. Rojas-Gamboa, Diego F. Hernandez Porras, M. Nowakowski ([arXiv:2612.01563](https://arxiv.org/abs/2612.01563), *Finite-Domain Positron Transport in Type Ia Supernova Ejecta*) study Finite-Domain Positron Transport in Type Ia Supernova Ejecta.

## Our Verified Contribution

1. **Universal ejecta-energy conservation proving under `eTrap + eEsc = eTot`, zero positron escape (`eEsc = 0`) holds IFF 100% of radioactive-decay positron kinetic energy deposits locally (`eTrap = eTot`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Type Ia Supernova Ejecta Positron Trapping-and-Escape Energy Conservation) (Python `0/0/0`, `e117b27f28a0ae37`):** exact-Q/integer verification.
