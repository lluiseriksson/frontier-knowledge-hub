# A magneto-convective origin for solar-wind Alfvenic fluctuations: Constructive Lean 4 Universal MHD-Fluctuation Split proving total coronal wave energy flux `pTot` partitioned into incompressible Alfvenic fluctuations `pAlf` and residual compressive modes `1 <= pCmp` (`pAlf + pCmp = pTot`) satisfies `pAlf < pTot` and `pTot - pAlf = pCmp`.

- **Original Paper:** R. J. Morton, Z. Huang, T. Schad et al., [arXiv:2611.34265](https://arxiv.org/abs/2611.34265)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8f7c7b4fd4c732f2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sw_alfven_mconv.py`](src/verify_sw_alfven_mconv.py), [`lean/SwAlfvenMconv.lean`](lean/SwAlfvenMconv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

R. J. Morton, Z. Huang, T. Schad et al. ([arXiv:2611.34265](https://arxiv.org/abs/2611.34265), *A magneto-convective origin for solar-wind Alfvenic fluctuations*) study A magneto-convective origin for solar-wind Alfvenic fluctuations.

## Our Verified Contribution

1. **Universal MHD-Fluctuation Split proving total coronal wave energy flux `pTot` partitioned into incompressible Alfvenic fluctuations `pAlf` and residual compressive modes `1 <= pCmp` (`pAlf + pCmp = pTot`) satisfies `pAlf < pTot` and `pTot - pAlf = pCmp`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Solar-Wind Magneto-Convective Alfvenic-vs-Compressive Wave-Energy Partition) (Python `0/0/0`, `8f7c7b4fd4c732f2`):** exact-Q/integer verification.
