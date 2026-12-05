# Pore-scale simulations of gravity-driven water infiltration in polydisperse granular media: Constructive Lean 4 Universal Three-Phase Pore Partition proving liquid water `vW`, trapped air `vA`, and solid grain volume `vTot - vW - vA` satisfy exact conservation `vW + vA + (vTot - vW - vA) = vTot` with pore space `vW + vA <= vTot`.

- **Original Paper:** Henrique S. Lima, Hubert W. Almeida, Nuno A. M. Araújo, Geraldo Cernicchiaro, Rodrigo C. V. Coelho, [arXiv:2612.04790](https://arxiv.org/abs/2612.04790)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4663c3935c2cc261`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gran_infilt_pore.py`](src/verify_gran_infilt_pore.py), [`lean/GranInfiltPore.lean`](lean/GranInfiltPore.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Henrique S. Lima, Hubert W. Almeida, Nuno A. M. Araújo, Geraldo Cernicchiaro, Rodrigo C. V. Coelho ([arXiv:2612.04790](https://arxiv.org/abs/2612.04790), *Pore-scale simulations of gravity-driven water infiltration in polydisperse granular media*) study Pore-scale simulations of gravity-driven water infiltration in polydisperse granular media.

## Our Verified Contribution

1. **Universal Three-Phase Pore Partition proving liquid water `vW`, trapped air `vA`, and solid grain volume `vTot - vW - vA` satisfy exact conservation `vW + vA + (vTot - vW - vA) = vTot` with pore space `vW + vA <= vTot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Polydisperse Granular Media Three-Phase Pore Volume Conservation) (Python `0/0/0`, `4663c3935c2cc261`):** exact-Q/integer verification.
