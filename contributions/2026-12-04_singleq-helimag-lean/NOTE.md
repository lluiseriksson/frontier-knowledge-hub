# Instability of single-$q$ helimagnets as an indicator of non-Heisenberg interactions: Constructive Lean 4 Universal Multi-q Stabilization proving biquadratic/non-Heisenberg multi-q magnetic energy `1 <= eMq` strictly below single-q helimagnet energy `e1q` (`eMq < e1q`) stabilizes the multi-q state by `e1q - eMq` with `1 ≤ e1q - eMq`, `e1q - eMq < e1q`, and `(e1q - eMq) + eMq = e1q`.

- **Original Paper:** Alaric L. Sanders, Nikita D. Andriushin, Darren C. Peets et al., [arXiv:2611.36566](https://arxiv.org/abs/2611.36566)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4e32fa637d19c72f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_singleq_helimag.py`](src/verify_singleq_helimag.py), [`lean/SingleqHelimag.lean`](lean/SingleqHelimag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alaric L. Sanders, Nikita D. Andriushin, Darren C. Peets et al. ([arXiv:2611.36566](https://arxiv.org/abs/2611.36566), *Instability of single-$q$ helimagnets as an indicator of non-Heisenberg interactions*) study Instability of single-$q$ helimagnets as an indicator of non-Heisenberg interactions.

## Our Verified Contribution

1. **Universal Multi-q Stabilization proving biquadratic/non-Heisenberg multi-q magnetic energy `1 <= eMq` strictly below single-q helimagnet energy `e1q` (`eMq < e1q`) stabilizes the multi-q state by `e1q - eMq` with `1 ≤ e1q - eMq`, `e1q - eMq < e1q`, and `(e1q - eMq) + eMq = e1q`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Non-Heisenberg Multi-q vs Single-q Helimagnet Instability Energy-Lowering Bound) (Python `0/0/0`, `4e32fa637d19c72f`):** exact-Q/integer verification.
