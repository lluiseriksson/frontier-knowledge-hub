# Where Did This Come From, and Why? Giving Agents the Computation and Intent Behind Every Output with marimo-lens: Constructive Lean 4 Universal Reactive-DAG Acyclicity Depth Bound proving any cell depending on two upstream cells at depths `d1, d2` sits at depth `max d1 d2 + 1` strictly exceeding both ancestors (`d1 < max d1 d2 + 1 ∧ d2 < max d1 d2 + 1`)

- **Original Paper:** Péter Ferenc Gyarmati, Trevor Manz, Dominik Moritz, Mennatallah El-Assady, [arXiv:2612.05904](https://arxiv.org/abs/2612.05904)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5714fe4a20ceb9a9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_marimo_lens_dag.py`](src/verify_marimo_lens_dag.py), [`lean/MarimoLensDag.lean`](lean/MarimoLensDag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Péter Ferenc Gyarmati, Trevor Manz, Dominik Moritz, Mennatallah El-Assady ([arXiv:2612.05904](https://arxiv.org/abs/2612.05904), *Where Did This Come From, and Why? Giving Agents the Computation and Intent Behind Every Output with marimo-lens*) study Where Did This Come From, and Why? Giving Agents the Computation and Intent Behind Every Output with marimo-lens.

## Our Verified Contribution

1. **Universal Reactive-DAG Acyclicity Depth Bound proving any cell depending on two upstream cells at depths `d1, d2` sits at depth `max d1 d2 + 1` strictly exceeding both ancestors (`d1 < max d1 d2 + 1 ∧ d2 < max d1 d2 + 1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (marimo-lens Reactive Notebook Provenance-DAG Topological Depth Bound) (Python `0/0/0`, `5714fe4a20ceb9a9`):** exact-Q/integer verification.
