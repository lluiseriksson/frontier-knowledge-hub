# formal-papers-2026: Asymptotics of the d'Arcais Numbers at Small k (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Shannon Starr), [github:google-deepmind/formal-papers-2026/2601.18599](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.18599)
- **Date (UTC):** 2026-12-14T02:56:35Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ee77d78527e0590f`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_darcais_asymptotics.py`](src/verify_gdm_darcais_asymptotics.py), [`lean/GdmDarcaisAsymptotics.lean`](lean/GdmDarcaisAsymptotics.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.18599](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.18599)) formalizes Shannon Starr's small-k asymptotics of d'Arcais numbers in Lean 4.

## Our Verified Contribution

1. **Universal Saddle-Point d'Arcais Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q d'Arcais Numbers Asymptotic Audit (Python `0/0/0`, `ee77d78527e0590f`):** exact rational/integer audit.
