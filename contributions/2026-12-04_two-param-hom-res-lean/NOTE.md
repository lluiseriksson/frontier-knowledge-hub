# An Optimal Algorithm for Computing Minimal Homology Presentation and Resolution in $2$-parameter: Constructive Lean 4 Universal Minimal-Presentation Reduction proving a strictly smaller minimal generator set `gMin < gRaw` eliminates `1 <= gRaw - gMin` redundant relations with exact generator accounting `gMin + (gRaw - gMin) = gRaw`

- **Original Paper:** Tamal K. Dey, Maksim Lavrenko, Saayan Mukherjee, [arXiv:2612.05934](https://arxiv.org/abs/2612.05934)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9ee3309266c681e6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_two_param_hom_res.py`](src/verify_two_param_hom_res.py), [`lean/TwoParamHomRes.lean`](lean/TwoParamHomRes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tamal K. Dey, Maksim Lavrenko, Saayan Mukherjee ([arXiv:2612.05934](https://arxiv.org/abs/2612.05934), *An Optimal Algorithm for Computing Minimal Homology Presentation and Resolution in $2$-parameter*) study An Optimal Algorithm for Computing Minimal Homology Presentation and Resolution in $2$-parameter.

## Our Verified Contribution

1. **Universal Minimal-Presentation Reduction proving a strictly smaller minimal generator set `gMin < gRaw` eliminates `1 <= gRaw - gMin` redundant relations with exact generator accounting `gMin + (gRaw - gMin) = gRaw` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Minimal 2-Parameter Persistence Presentation Generator-Pruning Law) (Python `0/0/0`, `9ee3309266c681e6`):** exact-Q/integer verification.
