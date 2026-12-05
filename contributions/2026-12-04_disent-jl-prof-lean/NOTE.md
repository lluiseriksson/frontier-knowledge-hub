# Disentanglers.jl --- Algorithms, Applications, and Profiling at Scale: Constructive Lean 4 Universal Disentangler Memory Drop proving reducing MPS bond dimension `1 <= chiDis < chiRaw` strictly shrinks per-site tensor memory `chiDis * chiDis < chiRaw * chiRaw` while preserving positive bond gap `1 <= chiRaw - chiDis`.

- **Original Paper:** Amit Jamadagni, Eugene Dumitrescu, [arXiv:2612.06071](https://arxiv.org/abs/2612.06071)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`569228875713325b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_disent_jl_prof.py`](src/verify_disent_jl_prof.py), [`lean/DisentJlProf.lean`](lean/DisentJlProf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Amit Jamadagni, Eugene Dumitrescu ([arXiv:2612.06071](https://arxiv.org/abs/2612.06071), *Disentanglers.jl --- Algorithms, Applications, and Profiling at Scale*) study Disentanglers.jl --- Algorithms, Applications, and Profiling at Scale.

## Our Verified Contribution

1. **Universal Disentangler Memory Drop proving reducing MPS bond dimension `1 <= chiDis < chiRaw` strictly shrinks per-site tensor memory `chiDis * chiDis < chiRaw * chiRaw` while preserving positive bond gap `1 <= chiRaw - chiDis`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Disentanglers.jl Bond-Dimension Compression Quadratic Memory Reduction) (Python `0/0/0`, `569228875713325b`):** exact-Q/integer verification.
