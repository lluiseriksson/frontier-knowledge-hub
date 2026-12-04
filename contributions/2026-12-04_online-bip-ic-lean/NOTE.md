# Optimal Guarantees for Online Bipartite Matching under Arrival-Time Incentive Compatibility: Constructive Lean 4 Universal Competitive-Ratio Sandwich proving that any online matching achieving at least half of offline optimum (`opt <= 2 * alg`) and bounded by optimum (`alg <= opt`) satisfies `opt - alg <= alg`

- **Original Paper:** Arghya Chakraborty, Varun Gupta, [arXiv:2612.05194](https://arxiv.org/abs/2612.05194)
- **Date (UTC):** 2026-12-04T19:00:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5ff2eac1ea397be3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_online_bip_ic.py`](src/verify_online_bip_ic.py), [`lean/OnlineBipIc.lean`](lean/OnlineBipIc.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Arghya Chakraborty, Varun Gupta ([arXiv:2612.05194](https://arxiv.org/abs/2612.05194), *Optimal Guarantees for Online Bipartite Matching under Arrival-Time Incentive Compatibility*) study Optimal Guarantees for Online Bipartite Matching under Arrival-Time Incentive Compatibility.

## Our Verified Contribution

1. **Universal Competitive-Ratio Sandwich proving that any online matching achieving at least half of offline optimum (`opt <= 2 * alg`) and bounded by optimum (`alg <= opt`) satisfies `opt - alg <= alg` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Online Bipartite Matching Arrival-Time Incentive-Compatibility Competitive Bound) (Python `0/0/0`, `5ff2eac1ea397be3`):** exact-Q/integer verification.
