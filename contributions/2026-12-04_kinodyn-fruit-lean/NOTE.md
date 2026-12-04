# Learning from kinodynamic demonstrations for robotic selective fruit harvesting: Constructive Lean 4 Universal Selective-Harvest Partition proving positive preserved unripe fruit `nSkip >= 1` under `nPick + nSkip = nCluster` enforces `nPick < nCluster`

- **Original Paper:** Alejandro Velasquez, Cindy Grimm, Joseph R. Davidson, [arXiv:2612.04687](https://arxiv.org/abs/2612.04687)
- **Date (UTC):** 2026-12-04T18:58:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fb8de2482a8e65b0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_kinodyn_fruit.py`](src/verify_kinodyn_fruit.py), [`lean/KinodynFruit.lean`](lean/KinodynFruit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alejandro Velasquez, Cindy Grimm, Joseph R. Davidson ([arXiv:2612.04687](https://arxiv.org/abs/2612.04687), *Learning from kinodynamic demonstrations for robotic selective fruit harvesting*) study Learning from kinodynamic demonstrations for robotic selective fruit harvesting.

## Our Verified Contribution

1. **Universal Selective-Harvest Partition proving positive preserved unripe fruit `nSkip >= 1` under `nPick + nSkip = nCluster` enforces `nPick < nCluster` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Kinodynamic Selective Fruit Harvesting Ripe-Cluster Partition Bound) (Python `0/0/0`, `fb8de2482a8e65b0`):** exact-Q/integer verification.
