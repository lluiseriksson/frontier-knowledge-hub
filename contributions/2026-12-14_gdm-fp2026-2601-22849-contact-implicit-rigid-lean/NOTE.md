# formal-papers-2026: Contact-Implicit Rigid Body Optimal Control (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Dietz-Albrecht-Frison), [github:google-deepmind/formal-papers-2026/2601.22849](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.22849)
- **Date (UTC):** 2026-12-14T17:04:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cf58b78c873379c0`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_contact_implicit_rigid.py`](src/verify_gdm_contact_implicit_rigid.py), [`lean/GdmContactImplicitRigid.lean`](lean/GdmContactImplicitRigid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.22849](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.22849)) formalizes Dietz, Albrecht, and Frison's contact-implicit rigid body optimal control with exact second-order derivatives in Lean 4.

## Our Verified Contribution

1. **Universal Complementarity-Hessian Control Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Contact-Implicit Optimal Control Audit (Python `0/0/0`, `cf58b78c873379c0`):** exact rational/integer audit.
