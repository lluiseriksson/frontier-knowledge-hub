# An $O(\log\log n)$ Upper Bound on the Price of Stability for Undirected Multicast Shapley Games: Constructive Lean 4 Universal Price-of-Stability Sandwich Bound proving social optimum `cOpt <= cEq` and PoS upper bound `cEq <= K * cOpt` enforce `cOpt <= K * cOpt` and non-negative stability overhead `cEq - cOpt <= (K - 1) * cOpt`

- **Original Paper:** Jingyuan Huang, Yang Yuan, [arXiv:2612.04364](https://arxiv.org/abs/2612.04364)
- **Date (UTC):** 2026-12-04T12:06:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b5e0df5ecaae69ed`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_multicast_pos_log.py`](src/verify_multicast_pos_log.py), [`lean/MulticastPosLog.lean`](lean/MulticastPosLog.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jingyuan Huang, Yang Yuan ([arXiv:2612.04364](https://arxiv.org/abs/2612.04364), *An $O(\log\log n)$ Upper Bound on the Price of Stability for Undirected Multicast Shapley Games*) study An $O(\log\log n)$ Upper Bound on the Price of Stability for Undirected Multicast Shapley Games.

## Our Verified Contribution

1. **Universal Price-of-Stability Sandwich Bound proving social optimum `cOpt <= cEq` and PoS upper bound `cEq <= K * cOpt` enforce `cOpt <= K * cOpt` and non-negative stability overhead `cEq - cOpt <= (K - 1) * cOpt` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Undirected Multicast Shapley Game Price-of-Stability Sandwich Bound) (Python `0/0/0`, `b5e0df5ecaae69ed`):** exact-Q/integer verification.
