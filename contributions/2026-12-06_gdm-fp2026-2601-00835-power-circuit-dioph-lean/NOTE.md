# formal-papers-2026: Diophantine Problem Related to Power Circuits (Constructive Lean 4.36.0 DAG Split)

- **Original Source:** Google DeepMind (formalizing Alexander Rybalov), [github:google-deepmind/formal-papers-2026/2601.00835](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00835)
- **Date (UTC):** 2026-12-06T12:58:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5fb34faebd38e2c8`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_power_circuit_dioph.py`](src/verify_gdm_power_circuit_dioph.py), [`lean/GdmPowerCircuitDioph.lean`](lean/GdmPowerCircuitDioph.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.00835](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00835)) formalizes Alexander Rybalov's Diophantine problem on power circuits in Lean 4.

## Our Verified Contribution

1. **Universal Power-Circuit DAG Marking Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Power-Circuit Marking Audit (Python `0/0/0`, `5fb34faebd38e2c8`):** exact-Q/integer verification.
