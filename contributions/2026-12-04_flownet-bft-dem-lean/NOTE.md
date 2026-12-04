# FlowNet: A Verifiable, Population-Scale Liquid-Democracy Tally over an $O(n)$ Byzantine-Fault-Tolerant Core: Constructive Lean 4 Universal BFT Quorum-Intersection Safety Bound proving in a `n = 3 * f + 1` committee with quorum `q = 2 * f + 1`, any two quorums overlap in at least `f + 1` validators (`f < 2 * q - n`), guaranteeing an honest witness

- **Original Paper:** Christopher J. Jackett, [arXiv:2612.04690](https://arxiv.org/abs/2612.04690)
- **Date (UTC):** 2026-12-04T18:58:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9d06e00f10da37cd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_flownet_bft_dem.py`](src/verify_flownet_bft_dem.py), [`lean/FlownetBftDem.lean`](lean/FlownetBftDem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Christopher J. Jackett ([arXiv:2612.04690](https://arxiv.org/abs/2612.04690), *FlowNet: A Verifiable, Population-Scale Liquid-Democracy Tally over an $O(n)$ Byzantine-Fault-Tolerant Core*) study FlowNet: A Verifiable, Population-Scale Liquid-Democracy Tally over an $O(n)$ Byzantine-Fault-Tolerant Core.

## Our Verified Contribution

1. **Universal BFT Quorum-Intersection Safety Bound proving in a `n = 3 * f + 1` committee with quorum `q = 2 * f + 1`, any two quorums overlap in at least `f + 1` validators (`f < 2 * q - n`), guaranteeing an honest witness (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (FlowNet Byzantine-Fault-Tolerant Liquid-Democracy Quorum-Intersection Theorem) (Python `0/0/0`, `9d06e00f10da37cd`):** exact-Q/integer verification.
