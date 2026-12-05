# Clustering leakage into estimated survey selection functions: a point-process framework generalising integral constraint: Constructive Lean 4 Universal Selection-Leakage Power Suppression proving clustering leakage `1 <= leak` (`leak < pTrue`) absorbed into the estimated radial selection function suppresses measured large-scale power to `pTrue - leak < pTrue` with `1 ≤ pTrue - leak` and `(pTrue - leak) + leak = pTrue`.

- **Original Paper:** Antonio Farina, Alfonso Veropalumbo, Benjamin R. Granett et al., [arXiv:2611.40879](https://arxiv.org/abs/2611.40879)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c367375a5910853a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_clust_sel_leak.py`](src/verify_clust_sel_leak.py), [`lean/ClustSelLeak.lean`](lean/ClustSelLeak.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Antonio Farina, Alfonso Veropalumbo, Benjamin R. Granett et al. ([arXiv:2611.40879](https://arxiv.org/abs/2611.40879), *Clustering leakage into estimated survey selection functions: a point-process framework generalising integral constraint*) study Clustering leakage into estimated survey selection functions: a point-process framework generalising integral constraint.

## Our Verified Contribution

1. **Universal Selection-Leakage Power Suppression proving clustering leakage `1 <= leak` (`leak < pTrue`) absorbed into the estimated radial selection function suppresses measured large-scale power to `pTrue - leak < pTrue` with `1 ≤ pTrue - leak` and `(pTrue - leak) + leak = pTrue`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Generalized Integral-Constraint Survey-Selection Clustering-Leakage Deficit) (Python `0/0/0`, `c367375a5910853a`):** exact-Q/integer verification.
