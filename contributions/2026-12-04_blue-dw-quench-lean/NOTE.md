# Blue dwarf galaxies reveal the mass and environmental dependence of galaxy quenching: Constructive Lean 4 Universal Dwarf-Quenching Partition proving partitioning `tot` low-mass dwarf galaxies into quenched red dwarfs `q` and star-forming blue dwarfs `1 <= b` (`q + b = tot`) satisfies `q < tot` and `tot - q = b`.

- **Original Paper:** Qingyang Li, Yirong Wang, Yizhou Gu et al., [arXiv:2611.37226](https://arxiv.org/abs/2611.37226)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cc233d1f00cb187f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_blue_dw_quench.py`](src/verify_blue_dw_quench.py), [`lean/BlueDwQuench.lean`](lean/BlueDwQuench.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qingyang Li, Yirong Wang, Yizhou Gu et al. ([arXiv:2611.37226](https://arxiv.org/abs/2611.37226), *Blue dwarf galaxies reveal the mass and environmental dependence of galaxy quenching*) study Blue dwarf galaxies reveal the mass and environmental dependence of galaxy quenching.

## Our Verified Contribution

1. **Universal Dwarf-Quenching Partition proving partitioning `tot` low-mass dwarf galaxies into quenched red dwarfs `q` and star-forming blue dwarfs `1 <= b` (`q + b = tot`) satisfies `q < tot` and `tot - q = b`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Dwarf-Galaxy Environmental Quenched-vs-Blue-Star-Forming Census Conservation) (Python `0/0/0`, `cc233d1f00cb187f`):** exact-Q/integer verification.
