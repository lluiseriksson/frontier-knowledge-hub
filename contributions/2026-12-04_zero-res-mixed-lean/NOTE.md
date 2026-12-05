# Review on zero-resistance phenomena in mixed phases: Constructive Lean 4 Universal Mixed-Phase Volume Conservation proving total sample volume `vTot` partitioned into percolating zero-resistance superconducting fraction `vSc` and coexisting normal-metal/insulating phase `1 <= vNor` (`vSc + vNor = vTot`) satisfies `vSc < vTot` and `vTot - vSc = vNor`.

- **Original Paper:** Ji-Hai Yuan, Ya-Dong Gu, Qing-Song Liu et al., [arXiv:2611.36438](https://arxiv.org/abs/2611.36438)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`37f4b80938aac02f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_zero_res_mixed.py`](src/verify_zero_res_mixed.py), [`lean/ZeroResMixed.lean`](lean/ZeroResMixed.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ji-Hai Yuan, Ya-Dong Gu, Qing-Song Liu et al. ([arXiv:2611.36438](https://arxiv.org/abs/2611.36438), *Review on zero-resistance phenomena in mixed phases*) study Review on zero-resistance phenomena in mixed phases.

## Our Verified Contribution

1. **Universal Mixed-Phase Volume Conservation proving total sample volume `vTot` partitioned into percolating zero-resistance superconducting fraction `vSc` and coexisting normal-metal/insulating phase `1 <= vNor` (`vSc + vNor = vTot`) satisfies `vSc < vTot` and `vTot - vSc = vNor`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Mixed-Phase Zero-Resistance Percolating Superconducting-vs-Normal Volume Split) (Python `0/0/0`, `37f4b80938aac02f`):** exact-Q/integer verification.
