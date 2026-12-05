# Macroscopic Rotational Constraints on the Neutron-Star Radius: Constructive Lean 4 Universal Keplerian Shedding Radius Bracket proving upper compactness stability ceiling `rMax` strictly exceeding centrifugal mass-shedding lower bound `1 <= rMin` (`rMin < rMax`) yields allowed equatorial radius window `1 <= rMax - rMin`, `2 <= rMax`, and `rMin + (rMax - rMin) = rMax`.

- **Original Paper:** A.A. Uleiev, A.G. Magner, S.P. Maydanyuk et al., [arXiv:2611.35703](https://arxiv.org/abs/2611.35703)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`bf24f284db75bca4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ns_rot_radbnd.py`](src/verify_ns_rot_radbnd.py), [`lean/NsRotRadbnd.lean`](lean/NsRotRadbnd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

A.A. Uleiev, A.G. Magner, S.P. Maydanyuk et al. ([arXiv:2611.35703](https://arxiv.org/abs/2611.35703), *Macroscopic Rotational Constraints on the Neutron-Star Radius*) study Macroscopic Rotational Constraints on the Neutron-Star Radius.

## Our Verified Contribution

1. **Universal Keplerian Shedding Radius Bracket proving upper compactness stability ceiling `rMax` strictly exceeding centrifugal mass-shedding lower bound `1 <= rMin` (`rMin < rMax`) yields allowed equatorial radius window `1 <= rMax - rMin`, `2 <= rMax`, and `rMin + (rMax - rMin) = rMax`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Macroscopic Mass-Shedding Rotational Lower Margin on Neutron-Star Radius) (Python `0/0/0`, `bf24f284db75bca4`):** exact-Q/integer verification.
