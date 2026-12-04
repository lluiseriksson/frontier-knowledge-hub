# The Cost of Replicability in Stochastic Bandits: Constructive Lean 4 Universal replicability-cost monotonicity proving higher per-arm replicability sample requirement (`nBase < nRep`) strictly increases total pull complexity across `1 <= K` arms (`K * nBase < K * nRep`)

- **Original Paper:** Rohan Deb, Arindam Banerjee, [arXiv:2612.00944](https://arxiv.org/abs/2612.00944)
- **Date (UTC):** 2026-12-04T07:17:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`02b5c64c88ef3d3f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_replicable_bandit.py`](src/verify_replicable_bandit.py), [`lean/ReplicableBandit.lean`](lean/ReplicableBandit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rohan Deb, Arindam Banerjee ([arXiv:2612.00944](https://arxiv.org/abs/2612.00944), *The Cost of Replicability in Stochastic Bandits*) study The Cost of Replicability in Stochastic Bandits.

## Our Verified Contribution

1. **Universal replicability-cost monotonicity proving higher per-arm replicability sample requirement (`nBase < nRep`) strictly increases total pull complexity across `1 <= K` arms (`K * nBase < K * nRep`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Replicable Stochastic-Bandit Sample-Complexity Overhead Bound) (Python `0/0/0`, `02b5c64c88ef3d3f`):** exact-Q/integer verification.
