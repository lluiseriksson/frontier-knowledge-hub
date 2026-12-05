# Efficient Simulation of Texture Evolution using Optimal Sampling: Constructive Lean 4 Universal Optimal-Sampling Work Reduction proving compact optimal orientation set `nOpt < nMC` integrated over `1 <= nStep` strain increments strictly slashes total crystal-plasticity evaluations `nStep * nOpt < nStep * nMC` by exact savings `nStep * (nMC - nOpt)`.

- **Original Paper:** Ralf Hielscher, Erik Wünsche, [arXiv:2612.06075](https://arxiv.org/abs/2612.06075)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6898565b477bdbec`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tex_evol_optsmp.py`](src/verify_tex_evol_optsmp.py), [`lean/TexEvolOptsmp.lean`](lean/TexEvolOptsmp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ralf Hielscher, Erik Wünsche ([arXiv:2612.06075](https://arxiv.org/abs/2612.06075), *Efficient Simulation of Texture Evolution using Optimal Sampling*) study Efficient Simulation of Texture Evolution using Optimal Sampling.

## Our Verified Contribution

1. **Universal Optimal-Sampling Work Reduction proving compact optimal orientation set `nOpt < nMC` integrated over `1 <= nStep` strain increments strictly slashes total crystal-plasticity evaluations `nStep * nOpt < nStep * nMC` by exact savings `nStep * (nMC - nOpt)`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Crystallographic Texture-Evolution Optimal Orientation-Sampling Speedup) (Python `0/0/0`, `6898565b477bdbec`):** exact-Q/integer verification.
