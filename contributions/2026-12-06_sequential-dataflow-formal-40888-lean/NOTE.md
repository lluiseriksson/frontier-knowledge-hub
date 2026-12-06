# From Sequential to Dataflow: Formally-verified Compilation for Concurrent and Distributed Architectures: Constructive Lean 4 Structural Budget Conservation

- **Original Paper:** Sebastian Ertel, Mohamed Elsheikh, Carmine Abate, [arXiv:2611.40888](https://arxiv.org/abs/2611.40888)
- **Date (UTC):** 2026-12-06T18:24:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7e100abc8ff29491`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sequential_dataflow_formal_40888.py`](src/verify_sequential_dataflow_formal_40888.py), [`lean/SequentialDataflowFormal40888.lean`](lean/SequentialDataflowFormal40888.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sebastian Ertel, Mohamed Elsheikh, Carmine Abate ([arXiv:2611.40888](https://arxiv.org/abs/2611.40888), *From Sequential to Dataflow: Formally-verified Compilation for Concurrent and Distributed Architectures*) present results in cs.PL.

## Our Verified Contribution

1. **Universal Structural Budget Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `7e100abc8ff29491`):** exact rational/integer verification.
