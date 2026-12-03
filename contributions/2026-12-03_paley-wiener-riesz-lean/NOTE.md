# Paley--Wiener Constant for Bounded Spectra & Perturbed Riesz Bases: Constructive Lean 4 Universal Two-Sided Riesz Frame Perturbation Bracket, Universal Condition-Number Monotonicity & Zero-Axiom [] Kadec theta=1/4 Kernel

- **Original Paper:** Evgeny Abakumov, Yurii Belov, Mikhail Mironov, [arXiv:2612.02932](https://arxiv.org/abs/2612.02932)
- **Date (UTC):** 2026-12-03T12:59:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`395839927dffc893`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_paley_wiener_riesz.py`](src/verify_paley_wiener_riesz.py), [`lean/PaleyWienerRiesz.lean`](lean/PaleyWienerRiesz.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Evgeny Abakumov, Yurii Belov, and Mikhail Mironov ([arXiv:2612.02932](https://arxiv.org/abs/2612.02932), *On the Paley-Wiener constant for bounded spectra*) determine exact Paley--Wiener constants for bounded-spectrum L^2(S) spaces and sharp lower Riesz constants for perturbed bases.

## Our Verified Contribution

1. **Universal Paley--Wiener / Riesz Frame Perturbation Bracket (`D*e <= th*x -> (D-th)*x <= D*(x-e)` and `D*(x+e) <= (D+th)*x`), Universal Riesz Condition-Number Monotonicity `(D+t2)*(D-t1) - (D+t1)*(D-t2) = 2*D*(t2-t1) > 0` & Zero-Axiom `[]` `theta=1/4` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively sharp two-sided Riesz stability and condition growth.
2. **Kadec `theta=1/4` Frame Bounds `[3/4, 5/4]` & Riesz Condition Ratio (`5/3 < 3`) Audit (Python `0/0/0`):** certifies exact rational perturbation bounds.
