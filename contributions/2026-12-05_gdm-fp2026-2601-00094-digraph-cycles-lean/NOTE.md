# formal-papers-2026: Longest Simple Digraph Cycles via Optimum Cycle Means (Constructive Lean 4.36.0 Karp Bound Split)

- **Original Source:** Google DeepMind (formalizing Ali Dasdan), [github:google-deepmind/formal-papers-2026/2601.00094](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00094)
- **Date (UTC):** 2026-12-06T05:26:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`317243d4b1f3439f`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_digraph_cycle_mean.py`](src/verify_gdm_digraph_cycle_mean.py), [`lean/GdmDigraphCycleMean.lean`](lean/GdmDigraphCycleMean.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.00094](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00094)) formalizes Ali Dasdan's optimum cycle-mean bounds for longest simple digraph cycles in Lean 4.

## Our Verified Contribution

1. **Universal Karp Cycle-Mean Bound Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Simple Cycle Weight Ceiling Audit (Python `0/0/0`, `317243d4b1f3439f`):** exact-Q/integer verification.
