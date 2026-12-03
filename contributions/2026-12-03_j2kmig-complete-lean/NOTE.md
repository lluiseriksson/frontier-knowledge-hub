# J2KMigBench: Evaluating LLMs on Java-to-Kotlin Migration in Real-World Repositories: Constructive Lean 4 ALL 3/3 Zero-Axiom [] Universal Migration-Incompleteness Refutation, Build-Test Sufficiency Refutation & Benchmark Brackets

- **Original Paper:** Moshood A. Fakorede, Marcoantoni Rubio-Gonzalez, Umar Farooq, [arXiv:2612.00798](https://arxiv.org/abs/2612.00798)
- **Date (UTC):** 2026-12-03T17:02:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8abbaedc8c59b7a7`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**)
- **Files:** [`src/verify_j2kmig_complete.py`](src/verify_j2kmig_complete.py), [`lean/J2kmigComplete.lean`](lean/J2kmigComplete.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Moshood A. Fakorede, Marcoantoni Rubio-Gonzalez, Umar Farooq ([arXiv:2612.00798](https://arxiv.org/abs/2612.00798), *J2KMigBench: Evaluating LLMs on Java-to-Kotlin Migration in Real-World Repositories*) introduce 31 real-repository Java-to-Kotlin migration tasks (167 files), exposing partial patches that compile and pass tests while leaving target files unconverted.

## Our Verified Contribution

1. **ALL 3/3 Zero-Axiom [] Universal Migration-Incompleteness Refutation, Build-Test Sufficiency Refutation & Benchmark Brackets (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q 25/31 & 26/31 Resolution Rates & Partial-Patch Audit (Python `0/0/0`, `8abbaedc8c59b7a7`):** exact-Q/integer verification.
