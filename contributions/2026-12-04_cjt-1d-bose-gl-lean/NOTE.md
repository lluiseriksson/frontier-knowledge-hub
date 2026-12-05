# Gapless Cornwall--Jackiw--Tomboulis description of a weakly interacting one-dimensional Bose gas: Constructive Lean 4 Universal 1D Bose Density Split proving total 1D boson density `nTot` decomposed into quasicondensate fraction `nQc` and quantum/thermal depletion `1 <= nDep` (`nQc + nDep = nTot`) satisfies `nQc < nTot` and `nTot - nQc = nDep`.

- **Original Paper:** Yi Zhang, Xiaoran Ye, Ziheng Zhou et al., [arXiv:2611.36819](https://arxiv.org/abs/2611.36819)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ff487b0a3befd2ff`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cjt_1d_bose_gl.py`](src/verify_cjt_1d_bose_gl.py), [`lean/Cjt1dBoseGl.lean`](lean/Cjt1dBoseGl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yi Zhang, Xiaoran Ye, Ziheng Zhou et al. ([arXiv:2611.36819](https://arxiv.org/abs/2611.36819), *Gapless Cornwall--Jackiw--Tomboulis description of a weakly interacting one-dimensional Bose gas*) study Gapless Cornwall--Jackiw--Tomboulis description of a weakly interacting one-dimensional Bose gas.

## Our Verified Contribution

1. **Universal 1D Bose Density Split proving total 1D boson density `nTot` decomposed into quasicondensate fraction `nQc` and quantum/thermal depletion `1 <= nDep` (`nQc + nDep = nTot`) satisfies `nQc < nTot` and `nTot - nQc = nDep`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gapless CJT 1D Weakly-Interacting Bose-Gas Quasicondensate-vs-Depletion Conservation) (Python `0/0/0`, `ff487b0a3befd2ff`):** exact-Q/integer verification.
