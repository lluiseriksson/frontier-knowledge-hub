# An Enriques Orbifold of the GTVW K3 Model from odd $\mathbb Z_4$ codes: Constructive Lean 4 Universal Free-Involution Euler Halving proving a free `Z2` quotient satisfies `chiCover = 2 * chiQuot` with `1 <= chiQuot`, strictly halving Euler characteristic `chiQuot < chiCover` with even cover invariant `chiCover % 2 = 0` (`chi(K3) = 24 = 2 * 12 = 2 * chi(Enriques)`).

- **Original Paper:** Rajae Sammani, Abdellah Sebbar, [arXiv:2612.06187](https://arxiv.org/abs/2612.06187)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`82c856bd6d22468a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_enriques_z4_k3.py`](src/verify_enriques_z4_k3.py), [`lean/EnriquesZ4K3.lean`](lean/EnriquesZ4K3.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rajae Sammani, Abdellah Sebbar ([arXiv:2612.06187](https://arxiv.org/abs/2612.06187), *An Enriques Orbifold of the GTVW K3 Model from odd $\mathbb Z_4$ codes*) study An Enriques Orbifold of the GTVW K3 Model from odd $\mathbb Z_4$ codes.

## Our Verified Contribution

1. **Universal Free-Involution Euler Halving proving a free `Z2` quotient satisfies `chiCover = 2 * chiQuot` with `1 <= chiQuot`, strictly halving Euler characteristic `chiQuot < chiCover` with even cover invariant `chiCover % 2 = 0` (`chi(K3) = 24 = 2 * 12 = 2 * chi(Enriques)`). (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Enriques Free Z2-Quotient of K3 Euler-Characteristic Halving Identity) (Python `0/0/0`, `82c856bd6d22468a`):** exact-Q/integer verification.
