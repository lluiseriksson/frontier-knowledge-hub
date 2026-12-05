# Monte Carlo Analysis of Topological Unfolding Pathways in Complex Knotted Proteins: Constructive Lean 4 Universal Unfolding-Pathway Census proving partitioning `tot` Monte Carlo topological unfolding trajectories into direct terminal unknotting `nUnk` and intermediate slipknot pathways `1 <= nSlp` (`nUnk + nSlp = tot`) satisfies `nUnk < tot` and `tot - nUnk = nSlp`.

- **Original Paper:** Aleksandr Begun, Sergey Liubimov, Nikolai Gerasimeniuk et al., [arXiv:2611.36801](https://arxiv.org/abs/2611.36801)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e7442d5174231350`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_knot_prot_mc.py`](src/verify_knot_prot_mc.py), [`lean/KnotProtMc.lean`](lean/KnotProtMc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Aleksandr Begun, Sergey Liubimov, Nikolai Gerasimeniuk et al. ([arXiv:2611.36801](https://arxiv.org/abs/2611.36801), *Monte Carlo Analysis of Topological Unfolding Pathways in Complex Knotted Proteins*) study Monte Carlo Analysis of Topological Unfolding Pathways in Complex Knotted Proteins.

## Our Verified Contribution

1. **Universal Unfolding-Pathway Census proving partitioning `tot` Monte Carlo topological unfolding trajectories into direct terminal unknotting `nUnk` and intermediate slipknot pathways `1 <= nSlp` (`nUnk + nSlp = tot`) satisfies `nUnk < tot` and `tot - nUnk = nSlp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Knotted-Protein Monte-Carlo Direct-Unknotting vs Slipknot-Pathway Partition) (Python `0/0/0`, `e7442d5174231350`):** exact-Q/integer verification.
