# Second-Order Detectability of Local Channel Perturbations with Random Codebooks: Constructive Lean 4 Universal Second-Order Detectability Monotonicity proving that increasing local perturbation magnitude `e1 <= e2` and blocklength `n1 <= n2` monotonically increases second-order detectability statistic `n1 * (e1 * e1) <= n2 * (e2 * e2)`

- **Original Paper:** Long Chen, Daming Cao, [arXiv:2612.05113](https://arxiv.org/abs/2612.05113)
- **Date (UTC):** 2026-12-04T19:00:14Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e5b3441a5d81b651`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_chan_pert_det.py`](src/verify_chan_pert_det.py), [`lean/ChanPertDet.lean`](lean/ChanPertDet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Long Chen, Daming Cao ([arXiv:2612.05113](https://arxiv.org/abs/2612.05113), *Second-Order Detectability of Local Channel Perturbations with Random Codebooks*) study Second-Order Detectability of Local Channel Perturbations with Random Codebooks.

## Our Verified Contribution

1. **Universal Second-Order Detectability Monotonicity proving that increasing local perturbation magnitude `e1 <= e2` and blocklength `n1 <= n2` monotonically increases second-order detectability statistic `n1 * (e1 * e1) <= n2 * (e2 * e2)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Second-Order Channel-Perturbation Detectability Quadratic SNR Monotonicity) (Python `0/0/0`, `e5b3441a5d81b651`):** exact-Q/integer verification.
