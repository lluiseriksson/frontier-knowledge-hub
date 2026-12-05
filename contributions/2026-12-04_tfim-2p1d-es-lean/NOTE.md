# Surface criticality in the low-energy entanglement spectrum of the (2+1)D transverse-field Ising model: Constructive Lean 4 Universal Entanglement-Cut Area-vs-Volume Partition proving separating `1 <= bdy` entanglement-cut boundary spins from a `tot`-spin 2D Ising cylinder (`bdy < tot`) leaves `tot - bdy` bulk spins with `1 ≤ tot - bdy`, `tot - bdy < tot`, and `(tot - bdy) + bdy = tot`.

- **Original Paper:** Jiwen Chen, Zhe Wang, Zheng Yan et al., [arXiv:2611.41113](https://arxiv.org/abs/2611.41113)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`26ba6582bbceae5a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tfim_2p1d_es.py`](src/verify_tfim_2p1d_es.py), [`lean/Tfim2p1dEs.lean`](lean/Tfim2p1dEs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiwen Chen, Zhe Wang, Zheng Yan et al. ([arXiv:2611.41113](https://arxiv.org/abs/2611.41113), *Surface criticality in the low-energy entanglement spectrum of the (2+1)D transverse-field Ising model*) study Surface criticality in the low-energy entanglement spectrum of the (2+1)D transverse-field Ising model.

## Our Verified Contribution

1. **Universal Entanglement-Cut Area-vs-Volume Partition proving separating `1 <= bdy` entanglement-cut boundary spins from a `tot`-spin 2D Ising cylinder (`bdy < tot`) leaves `tot - bdy` bulk spins with `1 ≤ tot - bdy`, `tot - bdy < tot`, and `(tot - bdy) + bdy = tot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit ((2+1)D TFIM Entanglement-Cut Boundary vs Bulk Site Conservation) (Python `0/0/0`, `26ba6582bbceae5a`):** exact-Q/integer verification.
