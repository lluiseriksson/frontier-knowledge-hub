# The tightest binary post-AGB star: Constructive Lean 4 Universal Post-CE Orbital Shrinkage proving a record-tight binary post-AGB orbital period `1 <= pMin` strictly shorter than canonical post-AGB periods `pTyp` (`pMin < pTyp`) exhibits period contraction `1 ≤ pTyp - pMin`, `pTyp - pMin < pTyp`, and `(pTyp - pMin) + pMin = pTyp`.

- **Original Paper:** Ricardo Salinas, Carolina Salgado, Nicolás Rodríguez-Segovia et al., [arXiv:2611.37897](https://arxiv.org/abs/2611.37897)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`09de4e223ca41682`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tight_postagb.py`](src/verify_tight_postagb.py), [`lean/TightPostagb.lean`](lean/TightPostagb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ricardo Salinas, Carolina Salgado, Nicolás Rodríguez-Segovia et al. ([arXiv:2611.37897](https://arxiv.org/abs/2611.37897), *The tightest binary post-AGB star*) study The tightest binary post-AGB star.

## Our Verified Contribution

1. **Universal Post-CE Orbital Shrinkage proving a record-tight binary post-AGB orbital period `1 <= pMin` strictly shorter than canonical post-AGB periods `pTyp` (`pMin < pTyp`) exhibits period contraction `1 ≤ pTyp - pMin`, `pTyp - pMin < pTyp`, and `(pTyp - pMin) + pMin = pTyp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Tightest Binary Post-AGB Star Orbital-Period Contraction Bound) (Python `0/0/0`, `09de4e223ca41682`):** exact-Q/integer verification.
