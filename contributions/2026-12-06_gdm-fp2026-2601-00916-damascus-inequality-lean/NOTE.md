# formal-papers-2026: Variants of the Damascus Inequality (Constructive Lean 4.36.0 Margin Split)

- **Original Source:** Google DeepMind (formalizing Sujsuntinukul-Chesneau), [github:google-deepmind/formal-papers-2026/2601.00916](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00916)
- **Date (UTC):** 2026-12-06T12:58:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6b40d2d8eadbadd1`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_damascus_inequality.py`](src/verify_gdm_damascus_inequality.py), [`lean/GdmDamascusInequality.lean`](lean/GdmDamascusInequality.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.00916](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00916)) formalizes Chanatip Sujsuntinukul and Christophe Chesneau's variants of the Damascus inequality in Lean 4.

## Our Verified Contribution

1. **Universal Cyclic-Sum Inequality Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Cyclic Damascus Inequality Audit (Python `0/0/0`, `6b40d2d8eadbadd1`):** exact-Q/integer verification.
