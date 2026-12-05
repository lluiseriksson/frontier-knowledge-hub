# Readout-aware quantum state discrimination with passive photonic devices: Constructive Lean 4 Universal POVM Outcome Partition proving correct-identification weight `pOk`, misidentification weight `pErr < pOk`, and inconclusive readout weight `tot - pOk - pErr` sum exactly to `pOk + pErr + (tot - pOk - pErr) = tot` with positive discrimination margin `1 <= pOk - pErr`.

- **Original Paper:** Mengfan Jiang, Abhinav Sinha, Lin Deng, Kai Wang, [arXiv:2612.05337](https://arxiv.org/abs/2612.05337)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`98c8e7dd2f1deb8c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pass_phot_qsd.py`](src/verify_pass_phot_qsd.py), [`lean/PassPhotQsd.lean`](lean/PassPhotQsd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mengfan Jiang, Abhinav Sinha, Lin Deng, Kai Wang ([arXiv:2612.05337](https://arxiv.org/abs/2612.05337), *Readout-aware quantum state discrimination with passive photonic devices*) study Readout-aware quantum state discrimination with passive photonic devices.

## Our Verified Contribution

1. **Universal POVM Outcome Partition proving correct-identification weight `pOk`, misidentification weight `pErr < pOk`, and inconclusive readout weight `tot - pOk - pErr` sum exactly to `pOk + pErr + (tot - pOk - pErr) = tot` with positive discrimination margin `1 <= pOk - pErr`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Passive Photonic Quantum State Discrimination Outcome Unitarity) (Python `0/0/0`, `98c8e7dd2f1deb8c`):** exact-Q/integer verification.
