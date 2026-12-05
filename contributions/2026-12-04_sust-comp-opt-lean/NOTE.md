# Resource Utilisation and Optimization for Sustainable Computing: Constructive Lean 4 Universal Consolidation Power-Savings Law proving consolidating workloads onto `kAct < nTot` servers each drawing `pIdle >= 1` idle watts strictly cuts datacenter idle draw `kAct * pIdle < nTot * pIdle` by exact `(nTot - kAct) * pIdle`

- **Original Paper:** Mayank Patel, Minal Bhise, [arXiv:2612.06143](https://arxiv.org/abs/2612.06143)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d576c4d535af7bbc`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sust_comp_opt.py`](src/verify_sust_comp_opt.py), [`lean/SustCompOpt.lean`](lean/SustCompOpt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mayank Patel, Minal Bhise ([arXiv:2612.06143](https://arxiv.org/abs/2612.06143), *Resource Utilisation and Optimization for Sustainable Computing*) study Resource Utilisation and Optimization for Sustainable Computing.

## Our Verified Contribution

1. **Universal Consolidation Power-Savings Law proving consolidating workloads onto `kAct < nTot` servers each drawing `pIdle >= 1` idle watts strictly cuts datacenter idle draw `kAct * pIdle < nTot * pIdle` by exact `(nTot - kAct) * pIdle` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sustainable-Computing Server-Consolidation Idle-Power Savings) (Python `0/0/0`, `d576c4d535af7bbc`):** exact-Q/integer verification.
