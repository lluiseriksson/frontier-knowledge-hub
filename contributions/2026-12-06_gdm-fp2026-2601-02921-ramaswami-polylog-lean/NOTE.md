# formal-papers-2026: Polylogarithm Ramaswami Translation Formulae (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Mehta-Saha), [github:google-deepmind/formal-papers-2026/2601.02921](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.02921)
- **Date (UTC):** 2026-12-07T08:20:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cdb04623999de891`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_ramaswami_polylog.py`](src/verify_gdm_ramaswami_polylog.py), [`lean/GdmRamaswamiPolylog.lean`](lean/GdmRamaswamiPolylog.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.02921](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.02921)) formalizes Pawan Singh Mehta and Biswajyoti Saha's Ramaswami-type polylogarithm translation formulae in Lean 4.

## Our Verified Contribution

1. **Universal Bernoulli-Polylogarithm Translation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Ramaswami Polylogarithm Audit (Python `0/0/0`, `cdb04623999de891`):** exact-Q/integer verification.
