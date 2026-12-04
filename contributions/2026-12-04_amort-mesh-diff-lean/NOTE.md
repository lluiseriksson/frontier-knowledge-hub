# Amortized Mesh Adaptation on Surfaces using Graph Neural Diffusion: Constructive Lean 4 Universal Triangle-Mesh Edge-Split Topological Invariance proving splitting one interior edge (`V' = V + 1`, `E' = E + 3`, `F' = F + 2`) strictly preserves the discrete Euler characteristic `(V' : Int) - E' + F' = (V : Int) - E + F`

- **Original Paper:** Erik Jansson, James Rowbottom, Chris Budd, Carola-Bibiane Schönlieb, Georg Maierhofer, [arXiv:2612.05316](https://arxiv.org/abs/2612.05316)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7cf042674fac34b0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_amort_mesh_diff.py`](src/verify_amort_mesh_diff.py), [`lean/AmortMeshDiff.lean`](lean/AmortMeshDiff.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Erik Jansson, James Rowbottom, Chris Budd, Carola-Bibiane Schönlieb, Georg Maierhofer ([arXiv:2612.05316](https://arxiv.org/abs/2612.05316), *Amortized Mesh Adaptation on Surfaces using Graph Neural Diffusion*) study Amortized Mesh Adaptation on Surfaces using Graph Neural Diffusion.

## Our Verified Contribution

1. **Universal Triangle-Mesh Edge-Split Topological Invariance proving splitting one interior edge (`V' = V + 1`, `E' = E + 3`, `F' = F + 2`) strictly preserves the discrete Euler characteristic `(V' : Int) - E' + F' = (V : Int) - E + F` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Amortized Surface Mesh Adaptation Edge-Split Euler-Characteristic Invariance) (Python `0/0/0`, `7cf042674fac34b0`):** exact-Q/integer verification.
