# Waiting for Gödel: Do Self-Improving Agents Improve at Improving?: Constructive Lean 4 Universal Second-Order Acceleration Equivalence proving for a non-decreasing improvement trajectory `s0 <= s1 <= s2`, accelerating gain per step (`s1 - s0 < s2 - s1`) holds if and only if strict discrete convexity `2 * s1 < s0 + s2` holds

- **Original Paper:** Anja Surina, Thomas Foster, Louis Kirsch, Edward Hughes, [arXiv:2612.06167](https://arxiv.org/abs/2612.06167)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5bbbf929618a7e1e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wait_godel_rsi.py`](src/verify_wait_godel_rsi.py), [`lean/WaitGodelRsi.lean`](lean/WaitGodelRsi.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anja Surina, Thomas Foster, Louis Kirsch, Edward Hughes ([arXiv:2612.06167](https://arxiv.org/abs/2612.06167), *Waiting for Gödel: Do Self-Improving Agents Improve at Improving?*) study Waiting for Gödel: Do Self-Improving Agents Improve at Improving?.

## Our Verified Contribution

1. **Universal Second-Order Acceleration Equivalence proving for a non-decreasing improvement trajectory `s0 <= s1 <= s2`, accelerating gain per step (`s1 - s0 < s2 - s1`) holds if and only if strict discrete convexity `2 * s1 < s0 + s2` holds (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Waiting-for-Godel Second-Order Meta-RSI Discrete-Convexity Equivalence) (Python `0/0/0`, `5bbbf929618a7e1e`):** exact-Q/integer verification.
