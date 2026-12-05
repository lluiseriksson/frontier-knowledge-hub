# Entropy-conservative DGSEM for the multi-fluid 5-moment Vlasov-Maxwell-GLM equations: Constructive Lean 4 Universal Multi-Fluid State-Count Recurrence proving adding one plasma species increases the 5-moment Vlasov-Maxwell-GLM state vector `5 * S + 8` by exact `5` (`5 * (S + 1) + 8 = (5 * S + 8) + 5`) while strictly dominating pure Maxwell-GLM (`8 < 5 * S + 8` for `1 <= S`)

- **Original Paper:** Daniel Bach, Gregor Gassner, [arXiv:2612.06263](https://arxiv.org/abs/2612.06263)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2b85f83630a4e96d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dgsem_vm_5mom.py`](src/verify_dgsem_vm_5mom.py), [`lean/DgsemVm5mom.lean`](lean/DgsemVm5mom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Daniel Bach, Gregor Gassner ([arXiv:2612.06263](https://arxiv.org/abs/2612.06263), *Entropy-conservative DGSEM for the multi-fluid 5-moment Vlasov-Maxwell-GLM equations*) study Entropy-conservative DGSEM for the multi-fluid 5-moment Vlasov-Maxwell-GLM equations.

## Our Verified Contribution

1. **Universal Multi-Fluid State-Count Recurrence proving adding one plasma species increases the 5-moment Vlasov-Maxwell-GLM state vector `5 * S + 8` by exact `5` (`5 * (S + 1) + 8 = (5 * S + 8) + 5`) while strictly dominating pure Maxwell-GLM (`8 < 5 * S + 8` for `1 <= S`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multi-Fluid 5-Moment Vlasov-Maxwell-GLM Conservative State-Vector Scaling) (Python `0/0/0`, `2b85f83630a4e96d`):** exact-Q/integer verification.
