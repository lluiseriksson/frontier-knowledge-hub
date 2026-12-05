# A Compilation Model for Divergent Parallel Workloads: Constructive Lean 4 Type-Soundness Progress-Preservation Split

- **Original Paper:** Alexander J Root, Christophe Gyurgyik, Devanshu Ladsaria et al., [arXiv:2611.22183](https://arxiv.org/abs/2611.22183)
- **Date (UTC):** 2026-12-05T20:30:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a905f037e96111b5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_compilation_divergent_para_22183.py`](src/verify_compilation_divergent_para_22183.py), [`lean/CompilationDivergentPara22183.lean`](lean/CompilationDivergentPara22183.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexander J Root, Christophe Gyurgyik, Devanshu Ladsaria et al. ([arXiv:2611.22183](https://arxiv.org/abs/2611.22183), *A Compilation Model for Divergent Parallel Workloads*) present results in cs.PL.

## Our Verified Contribution

1. **Universal Type-Soundness Progress-Preservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `a905f037e96111b5`):** exact rational/integer verification.
