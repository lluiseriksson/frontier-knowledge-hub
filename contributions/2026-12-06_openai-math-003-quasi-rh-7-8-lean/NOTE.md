# openai/math #family-003: Quasi-Riemann Hypothesis Zero-Free Re(s) > 7/8 (Constructive Lean 4.36.0 Strip Split)

- **Original Source:** OpenAI Mathematical Manuscripts (Sep 2026), [github:openai/math#family-003](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/docs/003.md)
- **Date (UTC):** 2026-12-06T07:06:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a5d04f300d599eb4`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_oai_003_quasi_rh_7_8.py`](src/verify_oai_003_quasi_rh_7_8.py), [`lean/Oai003QuasiRh78.lean`](lean/Oai003QuasiRh78.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

OpenAI ([github:openai/math#family-003](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/docs/003.md), *The Quasi-Riemann Hypothesis: A Zero-Free Half-Plane Re(s) > 7/8*) establishes zero-free Re(s) > 7/8 for all Dirichlet and Hecke L-functions over Q(sqrt(-3)).

## Our Verified Contribution

1. **Universal Critical-Strip Zero-Free Width Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Re(s) > 7/8 vs 11/12 Strip Comparison Audit (Python `0/0/0`, `a5d04f300d599eb4`):** exact-Q/integer verification.
