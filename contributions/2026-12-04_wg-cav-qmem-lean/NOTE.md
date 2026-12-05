# Efficient integrated quantum memory based on a waveguide cavity: Constructive Lean 4 Universal Split Conservation proving retrieved photonic echo efficiency `eRet` and intracavity absorption decay `1 <= eDec` (`eRet + eDec = eTot`) satisfies `eRet < nTot` and `nTot - eRet = eDec`

- **Original Paper:** Pei-Xi Liu, Yi-Xin Xiao, Tian-Xiang Zhu et al., [arXiv:2611.40456](https://arxiv.org/abs/2611.40456)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`42727cd7fa4da172`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_wg_cav_qmem.py`](src/verify_wg_cav_qmem.py), [`lean/WgCavQmem.lean`](lean/WgCavQmem.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pei-Xi Liu, Yi-Xin Xiao, Tian-Xiang Zhu et al. ([arXiv:2611.40456](https://arxiv.org/abs/2611.40456), *Efficient integrated quantum memory based on a waveguide cavity*) study Efficient integrated quantum memory based on a waveguide cavity.

## Our Verified Contribution

1. **Universal Split Conservation proving retrieved photonic echo efficiency `eRet` and intracavity absorption decay `1 <= eDec` (`eRet + eDec = eTot`) satisfies `eRet < nTot` and `nTot - eRet = eDec` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Waveguide-Cavity Integrated Quantum Memory Storage-vs-Loss Partition) (Python `0/0/0`, `42727cd7fa4da172`):** exact-Q/integer verification.
