# A Discrete-Event Simulation Framework for High-Bandwidth Flash: Constructive Lean 4 Universal DES Flash-Channel Queue Conservation proving initial backlog `q0` plus arrivals `nArr` equaling completions `nDep` plus end backlog `q1` (`q0 + nArr = nDep + q1`) enforces `nDep <= q0 + nArr ∧ q1 = q0 + nArr - nDep`

- **Original Paper:** Duo Zhang, Younghoon Min, Jongryool Kim, [arXiv:2612.04793](https://arxiv.org/abs/2612.04793)
- **Date (UTC):** 2026-12-04T18:59:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0eef48b0ed100573`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hbf_des_sim.py`](src/verify_hbf_des_sim.py), [`lean/HbfDesSim.lean`](lean/HbfDesSim.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Duo Zhang, Younghoon Min, Jongryool Kim ([arXiv:2612.04793](https://arxiv.org/abs/2612.04793), *A Discrete-Event Simulation Framework for High-Bandwidth Flash*) study A Discrete-Event Simulation Framework for High-Bandwidth Flash.

## Our Verified Contribution

1. **Universal DES Flash-Channel Queue Conservation proving initial backlog `q0` plus arrivals `nArr` equaling completions `nDep` plus end backlog `q1` (`q0 + nArr = nDep + q1`) enforces `nDep <= q0 + nArr ∧ q1 = q0 + nArr - nDep` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (High-Bandwidth Flash Discrete-Event Queue Flow Conservation) (Python `0/0/0`, `0eef48b0ed100573`):** exact-Q/integer verification.
