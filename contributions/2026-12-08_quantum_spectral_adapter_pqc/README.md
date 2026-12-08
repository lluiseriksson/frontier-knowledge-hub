# Quantum Spectral Adapter: Parameter-Efficient Fine-Tuning via Spectral-Block PQCs

- **arXiv ID:** `2612.10917` (`quant-ph`)
- **Authors:** Zhaoqun Sun, Ningyi Xie, Jinshan Zhang, Jiaqi Liu, Wending Zhao
- **Paper:** *Quantum Spectral Adapter: Parameter-Efficient Fine-Tuning of Large Language Models via Spectral-Block Parameterized Quantum Circuits*
- **Corpus Coordinates:** Batch 251 (`#1960`), `SW=19967`, `CN=18471`

## Summary of Verified Results

1. **Exact Spectral-Block Partition & Frobenius Norm Conservation (`eq:blocks`, `eq:residual`):**
   Pure-`Fraction` orthogonal matrix algebra verifies $W = W_{\mathrm{rest}} + \sum_{s=1}^S U_s \Sigma_s V_s^\top$ and exact Pythagorean Frobenius energy splitting $\|W\|_F^2 = \|W_{\mathrm{rest}}\|_F^2 + \sum_{s=1}^S \|\Sigma_s\|_F^2$, alongside block-diagonal PQC updates $\Delta W(\boldsymbol{\theta}) = \sum_{s=1}^S U_s M_s(\boldsymbol{\theta}) V_s^\top$ preserving Frobenius energy orthogonally across spectral blocks.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/QuantumSpectralAdapterPqc.lean` provides 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for spectral-block rank truncation, Frobenius energy nonnegativity and additivity, Eckart-Young residual monotonicity, and unitary/PQC parameter budgets.

## Verification

- Python (`python -W error verify_quantum_spectral_adapter_pqc.py`): zero-float exact rational orthogonal matrix verification.
- Lean 4.36.0 (`lean/QuantumSpectralAdapterPqc.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
