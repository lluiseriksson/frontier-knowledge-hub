# formal-papers-2026: Vigemers XOR-Based Minimizers (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Ingels-Limasset-Marchet), [github:google-deepmind/formal-papers-2026/2602.03337](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.03337)
- **Date (UTC):** 2026-12-15T08:10:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`01c49919d689bc6b`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_vigemers_xor_minimizer.py`](src/verify_gdm_vigemers_xor_minimizer.py), [`lean/GdmVigemersXorMinimizer.lean`](lean/GdmVigemersXorMinimizer.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.03337](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.03337)) formalizes Ingels, Limasset, and Marchet's Vigemers counting for XOR-based k-mer minimizers in Lean 4.

## Our Verified Contribution

1. **Universal Minimizer-Collision Counting Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Vigemers XOR Minimizer Audit (Python `0/0/0`, `01c49919d689bc6b`):** exact rational/integer audit.
