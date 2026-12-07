# formal-papers-2026: Fixpoint Semantics for DatalogMTL with Negation (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Samuele Pollaci), [github:google-deepmind/formal-papers-2026/2601.03841](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.03841)
- **Date (UTC):** 2026-12-07T14:45:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0fa51b85ee02fcb6`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_datalogmtl_fixpoint.py`](src/verify_gdm_datalogmtl_fixpoint.py), [`lean/GdmDatalogmtlFixpoint.lean`](lean/GdmDatalogmtlFixpoint.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.03841](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.03841)) formalizes Samuele Pollaci's fixpoint semantics for DatalogMTL with negation in Lean 4.

## Our Verified Contribution

1. **Universal Kleene-Least-Fixpoint Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q DatalogMTL Fixpoint Audit (Python `0/0/0`, `0fa51b85ee02fcb6`):** exact-Q/integer verification.
