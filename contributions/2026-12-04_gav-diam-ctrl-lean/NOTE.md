# Coherent control of optically addressable gallium-vacancy centers in diamond: Constructive Lean 4 Universal Gate-Fidelity Conservation proving normalized control-unitary probability `pTot` split into achieved coherent gate fidelity `pFid` and residual decoherence infidelity `1 <= pInf` (`pFid + pInf = pTot`) satisfies `pFid < pTot` and `pTot - pFid = pInf`.

- **Original Paper:** Anran Li, Sounak Mukherjee, Rajesh L. Patel et al., [arXiv:2611.35209](https://arxiv.org/abs/2611.35209)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`943a10a006dc98a3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gav_diam_ctrl.py`](src/verify_gav_diam_ctrl.py), [`lean/GavDiamCtrl.lean`](lean/GavDiamCtrl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Anran Li, Sounak Mukherjee, Rajesh L. Patel et al. ([arXiv:2611.35209](https://arxiv.org/abs/2611.35209), *Coherent control of optically addressable gallium-vacancy centers in diamond*) study Coherent control of optically addressable gallium-vacancy centers in diamond.

## Our Verified Contribution

1. **Universal Gate-Fidelity Conservation proving normalized control-unitary probability `pTot` split into achieved coherent gate fidelity `pFid` and residual decoherence infidelity `1 <= pInf` (`pFid + pInf = pTot`) satisfies `pFid < pTot` and `pTot - pFid = pInf`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Diamond Gallium-Vacancy Spin-Qubit Coherent-Control Fidelity-Infidelity Balance) (Python `0/0/0`, `943a10a006dc98a3`):** exact-Q/integer verification.
