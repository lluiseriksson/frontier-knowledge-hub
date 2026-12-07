# formal-papers-2026: Diffusion vs Quantum Order Finding and Factoring (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Cadavid-Jorgenson-Smajlovic et al.), [github:google-deepmind/formal-papers-2026/2601.02518](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.02518)
- **Date (UTC):** 2026-12-07T05:22:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6cb37a7d710b7510`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_diffusion_quantum_factor.py`](src/verify_gdm_diffusion_quantum_factor.py), [`lean/GdmDiffusionQuantumFactor.lean`](lean/GdmDiffusionQuantumFactor.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.02518](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.02518)) formalizes Cadavid, Hoyos, Jorgenson, Smajlovic, and Velez's diffusion vs quantum computation comparison for order finding and factoring in Lean 4.

## Our Verified Contribution

1. **Universal Heat-Kernel Spectral Order Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Diffusion Order-Finding Audit (Python `0/0/0`, `6cb37a7d710b7510`):** exact-Q/integer verification.
