# Cesaro Averages Along Polynomial Times: Constructive Lean 4 Universal Quadratic-Polynomial Modular Periodicity P(n+m) - P(n) = m*(a*(2n+m)+b), Universal Square Mod-4 Residue Obstruction (in {0,1}) & Zero-Axiom [] Period-4 Kernel

- **Original Paper:** Mathieu Sablik, Juan Pablo Sepúlveda, [arXiv:2612.02718](https://arxiv.org/abs/2612.02718)
- **Date (UTC):** 2026-12-03T13:00:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d28bc5c3f05bea1e`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_polynomial_cesaro_residues.py`](src/verify_polynomial_cesaro_residues.py), [`lean/PolynomialCesaroResidues.lean`](lean/PolynomialCesaroResidues.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mathieu Sablik and Juan Pablo Sepúlveda ([arXiv:2612.02718](https://arxiv.org/abs/2612.02718), *Cesaro averages along polynomial times*) prove that polynomial-time Cesaro limits for cellular automata depend exclusively on the polynomial's value distributions modulo positive integers.

## Our Verified Contribution

1. **Universal Quadratic-Polynomial Modular Periodicity `P(n+m) - P(n) = m*(a*(2n+m)+b)` (exact period `m` modulo `m`), Universal Square Mod-4 Residue Dichotomy (`(n*n) % 4 = 0 ∨ (n*n) % 4 = 1`, exact zero Cesaro density on `{2, 3}`) & Zero-Axiom `[]` Period-4 Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively modular periodicity and residue density obstructions.
2. **Quadratic Polynomial Periodicity (`m = 3, 4, 5, 7`) & `n^2 mod 4` Cesaro Distribution (`{0:1/2, 1:1/2, 2:0, 3:0}`) Audit (Python `0/0/0`):** certifies exact rational modular distributions.
