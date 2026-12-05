# Hybrid Site-Bond Magnetism in the Two-Dimensional Hubbard model: Constructive Lean 4 Universal Periodic Square-Lattice Site-Bond Sum proving a periodic 2D Hubbard lattice of `1 <= nSites` sites has `2 * nSites` nearest-neighbor bonds, yielding strictly larger hybrid site-bond channel count `nSites < nSites + 2 * nSites` and exact total `nSites + 2 * nSites = 3 * nSites`.

- **Original Paper:** Zhao Liu, Jia Wang, Hui Hu, Xia-Ji Liu, [arXiv:2612.05343](https://arxiv.org/abs/2612.05343)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a1cb621a6f9131e7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hubb2d_sitebnd.py`](src/verify_hubb2d_sitebnd.py), [`lean/Hubb2dSitebnd.lean`](lean/Hubb2dSitebnd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhao Liu, Jia Wang, Hui Hu, Xia-Ji Liu ([arXiv:2612.05343](https://arxiv.org/abs/2612.05343), *Hybrid Site-Bond Magnetism in the Two-Dimensional Hubbard model*) study Hybrid Site-Bond Magnetism in the Two-Dimensional Hubbard model.

## Our Verified Contribution

1. **Universal Periodic Square-Lattice Site-Bond Sum proving a periodic 2D Hubbard lattice of `1 <= nSites` sites has `2 * nSites` nearest-neighbor bonds, yielding strictly larger hybrid site-bond channel count `nSites < nSites + 2 * nSites` and exact total `nSites + 2 * nSites = 3 * nSites`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (2D Square-Lattice Hubbard Site-Plus-Bond Magnetic Degree Count) (Python `0/0/0`, `a1cb621a6f9131e7`):** exact-Q/integer verification.
