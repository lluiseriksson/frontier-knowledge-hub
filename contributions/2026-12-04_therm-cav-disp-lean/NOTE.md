# Quantum displacement sensing with a superconducting microwave cavity containing more than 1000 thermal photons: Constructive Lean 4 Universal Hot-Cavity Variance Lower Bound proving a microwave mode with `1000 <= nTh` mean thermal photons has vacuum-normalized thermal variance `2 * nTh + 1 >= 2001`, strictly above unity vacuum noise (`1 < 2 * nTh + 1`) with odd integer parity `(2 * nTh + 1) % 2 = 1`.

- **Original Paper:** Sridhar Prabhu, Saeed A. Khan, Mandar M. Sohoni, Ishaan Kannan, Xingrui Song, Mathieu Ouellet, Ryotatsu Yanagimoto, Saswata Roy, Alen Senanian, Jordan Cotler, Valla Fatemi, Peter L. McMahon, [arXiv:2612.06205](https://arxiv.org/abs/2612.06205)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ec2213f103d2336c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_therm_cav_disp.py`](src/verify_therm_cav_disp.py), [`lean/ThermCavDisp.lean`](lean/ThermCavDisp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sridhar Prabhu, Saeed A. Khan, Mandar M. Sohoni, Ishaan Kannan, Xingrui Song, Mathieu Ouellet, Ryotatsu Yanagimoto, Saswata Roy, Alen Senanian, Jordan Cotler, Valla Fatemi, Peter L. McMahon ([arXiv:2612.06205](https://arxiv.org/abs/2612.06205), *Quantum displacement sensing with a superconducting microwave cavity containing more than 1000 thermal photons*) study Quantum displacement sensing with a superconducting microwave cavity containing more than 1000 thermal photons.

## Our Verified Contribution

1. **Universal Hot-Cavity Variance Lower Bound proving a microwave mode with `1000 <= nTh` mean thermal photons has vacuum-normalized thermal variance `2 * nTh + 1 >= 2001`, strictly above unity vacuum noise (`1 < 2 * nTh + 1`) with odd integer parity `(2 * nTh + 1) % 2 = 1`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hot Microwave-Cavity Thermal-State Quadrature Variance Scaling Identity) (Python `0/0/0`, `ec2213f103d2336c`):** exact-Q/integer verification.
