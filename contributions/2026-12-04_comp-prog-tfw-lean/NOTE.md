# Compiling Deterministic and Continuous Programs into Pretrained Transformer Weights: Constructive Lean 4 Universal Program-Compilation Depth Conservation proving compiled sequential steps `nSteps` plus spare layers `nSpare` equal transformer depth `nLayers` (`nSteps <= nLayers ∧ nLayers - nSteps = nSpare`)

- **Original Paper:** Mark Marosi, [arXiv:2612.04520](https://arxiv.org/abs/2612.04520)
- **Date (UTC):** 2026-12-04T18:58:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c89bf08866b785b0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_comp_prog_tfw.py`](src/verify_comp_prog_tfw.py), [`lean/CompProgTfw.lean`](lean/CompProgTfw.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mark Marosi ([arXiv:2612.04520](https://arxiv.org/abs/2612.04520), *Compiling Deterministic and Continuous Programs into Pretrained Transformer Weights*) study Compiling Deterministic and Continuous Programs into Pretrained Transformer Weights.

## Our Verified Contribution

1. **Universal Program-Compilation Depth Conservation proving compiled sequential steps `nSteps` plus spare layers `nSpare` equal transformer depth `nLayers` (`nSteps <= nLayers ∧ nLayers - nSteps = nSpare`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Compiled-Program Pretrained Transformer Layer-Depth Capacity Bound) (Python `0/0/0`, `c89bf08866b785b0`):** exact-Q/integer verification.
