# formal-papers-2026: Characteristic-Based PINNs for Discontinuous Advection (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Khosravi-Tatari), [github:google-deepmind/formal-papers-2026/2601.20978](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.20978)
- **Date (UTC):** 2026-12-14T12:08:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2b36b1c32afe0626`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_char_pinn_advection.py`](src/verify_gdm_char_pinn_advection.py), [`lean/GdmCharPinnAdvection.lean`](lean/GdmCharPinnAdvection.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.20978](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.20978)) formalizes Khosravi and Tatari's characteristic-based PINNs for discontinuous advection equations in Lean 4.

## Our Verified Contribution

1. **Universal Characteristic-Curve Transport Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Characteristic PINN Advection Audit (Python `0/0/0`, `2b36b1c32afe0626`):** exact rational/integer audit.
