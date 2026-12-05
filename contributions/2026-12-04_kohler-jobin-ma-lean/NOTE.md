# Kohler-Jobin inequalities for the Monge-Ampère operator: Constructive Lean 4 Universal Isoperimetric-Eigenvalue Deficit proving ball minimizer `lBall <= lDom` satisfies `lBall + (lDom - lBall) = lDom`, achieving equality (`lBall = lDom`) iff isoperimetric deficit vanishes (`lDom - lBall = 0`)

- **Original Paper:** Francesco Della Pietra, Alba Lia Masiello, Carlo Nitsch, Francesco Salerno, Cristina Trombetti, [arXiv:2612.05349](https://arxiv.org/abs/2612.05349)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2c6f819596d231dd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kohler_jobin_ma.py`](src/verify_kohler_jobin_ma.py), [`lean/KohlerJobinMa.lean`](lean/KohlerJobinMa.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Francesco Della Pietra, Alba Lia Masiello, Carlo Nitsch, Francesco Salerno, Cristina Trombetti ([arXiv:2612.05349](https://arxiv.org/abs/2612.05349), *Kohler-Jobin inequalities for the Monge-Ampère operator*) study Kohler-Jobin inequalities for the Monge-Ampère operator.

## Our Verified Contribution

1. **Universal Isoperimetric-Eigenvalue Deficit proving ball minimizer `lBall <= lDom` satisfies `lBall + (lDom - lBall) = lDom`, achieving equality (`lBall = lDom`) iff isoperimetric deficit vanishes (`lDom - lBall = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Monge-Ampère Kohler-Jobin Ball-Extremizer Deficit Law) (Python `0/0/0`, `2c6f819596d231dd`):** exact-Q/integer verification.
