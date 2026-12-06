# formal-papers-2026: Symplectic & Lagrangian Structures of Kuramoto Oscillators (Constructive Lean 4.36.0 Energy Split)

- **Original Source:** Google DeepMind (formalizing Kouchekian-Teodorescu), [github:google-deepmind/formal-papers-2026/2601.00113](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00113)
- **Date (UTC):** 2026-12-06T05:26:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d2ff53e23606d2df`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_kuramoto_sympl.py`](src/verify_gdm_kuramoto_sympl.py), [`lean/GdmKuramotoSympl.lean`](lean/GdmKuramotoSympl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.00113](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00113)) formalizes Kouchekian and Teodorescu's symplectic and Lagrangian Kuramoto formulations in Lean 4.

## Our Verified Contribution

1. **Universal Symplectic-Phase Kuramoto Energy Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Oscillator Frequency vs Coupling Audit (Python `0/0/0`, `d2ff53e23606d2df`):** exact-Q/integer verification.
