# Artificial compressibility for the Navier--Stokes equations: parameter-robust estimates and divergence compatible POD pressure evolution: Constructive Lean 4 Universal POD Modal-Energy Conservation proving retained POD basis energy `ePod` plus truncated tail modes `eTail` (`ePod + eTail = eTot`) satisfy `ePod <= eTot ∧ eTot - ePod = eTail`

- **Original Paper:** Rihui Lan, Junyue Wang, Jorge Reyes, [arXiv:2612.04821](https://arxiv.org/abs/2612.04821)
- **Date (UTC):** 2026-12-04T18:59:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c9fde03edfb9511e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_art_comp_pod_ns.py`](src/verify_art_comp_pod_ns.py), [`lean/ArtCompPodNs.lean`](lean/ArtCompPodNs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rihui Lan, Junyue Wang, Jorge Reyes ([arXiv:2612.04821](https://arxiv.org/abs/2612.04821), *Artificial compressibility for the Navier--Stokes equations: parameter-robust estimates and divergence compatible POD pressure evolution*) study Artificial compressibility for the Navier--Stokes equations: parameter-robust estimates and divergence compatible POD pressure evolution.

## Our Verified Contribution

1. **Universal POD Modal-Energy Conservation proving retained POD basis energy `ePod` plus truncated tail modes `eTail` (`ePod + eTail = eTot`) satisfy `ePod <= eTot ∧ eTot - ePod = eTail` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Artificial-Compressibility Navier-Stokes POD Modal-Energy Conservation) (Python `0/0/0`, `c9fde03edfb9511e`):** exact-Q/integer verification.
