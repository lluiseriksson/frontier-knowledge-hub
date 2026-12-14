# formal-papers-2026: Gated Multi-Fidelity Physics-Informed Networks (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Imanov-Turhan-Jafarli), [github:google-deepmind/formal-papers-2026/2602.01176](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.01176)
- **Date (UTC):** 2026-12-14T23:34:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fcd04b3fcda745ff`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_gated_multifidelity_pinn.py`](src/verify_gdm_gated_multifidelity_pinn.py), [`lean/GdmGatedMultifidelityPinn.lean`](lean/GdmGatedMultifidelityPinn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.01176](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.01176)) formalizes Imanov, Turhan, and Jafarli's gated multi-fidelity physics-informed networks with provable sample savings in Lean 4.

## Our Verified Contribution

1. **Universal Multi-Fidelity Conformal-Risk Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Gated Multi-Fidelity PINN Audit (Python `0/0/0`, `fcd04b3fcda745ff`):** exact rational/integer audit.
