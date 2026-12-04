# Polynomial Matrix Inequalities for the Identification of Markovian Open Quantum Systems: Constructive Lean 4 Universal 2x2 Kossakowski Sylvester-SOS identity proving `a * (a*x*x + 2*b*x*y + d*y*y) = (a*x + b*y)*(a*x + b*y) + (a*d - b*b)*(y*y)`, certifying physical complete positivity (`>= 0`) whenever `a >= 0` and `a*d >= b*b`

- **Original Paper:** Waqas Parvaiz, Ales Woodecki, Georgios Korpas, Jakub Marecek, [arXiv:2612.00808](https://arxiv.org/abs/2612.00808)
- **Date (UTC):** 2026-12-04T04:50:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e59916ac926f1b63`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gksl_kossakowski_p.py`](src/verify_gksl_kossakowski_p.py), [`lean/GkslKossakowskiP.lean`](lean/GkslKossakowskiP.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Waqas Parvaiz, Ales Woodecki, Georgios Korpas, Jakub Marecek ([arXiv:2612.00808](https://arxiv.org/abs/2612.00808), *Polynomial Matrix Inequalities for the Identification of Markovian Open Quantum Systems*) study Polynomial Matrix Inequalities for the Identification of Markovian Open Quantum Systems.

## Our Verified Contribution

1. **Universal 2x2 Kossakowski Sylvester-SOS identity proving `a * (a*x*x + 2*b*x*y + d*y*y) = (a*x + b*y)*(a*x + b*y) + (a*d - b*b)*(y*y)`, certifying physical complete positivity (`>= 0`) whenever `a >= 0` and `a*d >= b*b` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GKSL Markovian Open Quantum System 2x2 Kossakowski Matrix Exact PSD Completion) (Python `0/0/0`, `e59916ac926f1b63`):** exact-Q/integer verification.
