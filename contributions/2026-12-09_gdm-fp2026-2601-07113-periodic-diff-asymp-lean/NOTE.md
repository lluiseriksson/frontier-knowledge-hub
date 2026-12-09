# formal-papers-2026: Periodic Linear Difference Equation Asymptotics (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Natham Aguirre), [github:google-deepmind/formal-papers-2026/2601.07113](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07113)
- **Date (UTC):** 2026-12-09T12:31:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`89e4d1cfca18072e`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_periodic_diff_asymp.py`](src/verify_gdm_periodic_diff_asymp.py), [`lean/GdmPeriodicDiffAsymp.lean`](lean/GdmPeriodicDiffAsymp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.07113](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07113)) formalizes Natham Aguirre's periodic linear difference asymptotics for discrimination training in Lean 4.

## Our Verified Contribution

1. **Universal Floquet Monodromy Mode Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Periodic Difference Asymptotics Audit (Python `0/0/0`, `89e4d1cfca18072e`):** exact-Q/integer verification.
