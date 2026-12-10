# Non-Blocking Fault Current Limiting Control of Half-Bridge MMCs for MTDC Transmission: Constructive Lean 4 Structural Budget Conservation

- **Original Paper:** Pengxiang Huang, Shahil Shah, [arXiv:2609.00286](https://arxiv.org/abs/2609.00286)
- **Date (UTC):** 2026-12-10T08:34:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dfafdca511505b1e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_blocking_fault_current_lim_00286.py`](src/verify_blocking_fault_current_lim_00286.py), [`lean/BlockingFaultCurrentLim00286.lean`](lean/BlockingFaultCurrentLim00286.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pengxiang Huang, Shahil Shah ([arXiv:2609.00286](https://arxiv.org/abs/2609.00286), *Non-Blocking Fault Current Limiting Control of Half-Bridge MMCs for MTDC Transmission*) present results in eess.SY.

## Our Verified Contribution

1. **Universal Structural Budget Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `dfafdca511505b1e`):** exact rational/integer verification.
