# formal-papers-2026: Accelerated Inertial Gradient with Vanishing Tikhonov (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Adly-Ho-Nguyen), [github:google-deepmind/formal-papers-2026/2601.23035](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.23035)
- **Date (UTC):** 2026-12-14T18:41:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`664745a6b1513fee`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_inertial_tikhonov_grad.py`](src/verify_gdm_inertial_tikhonov_grad.py), [`lean/GdmInertialTikhonovGrad.lean`](lean/GdmInertialTikhonovGrad.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.23035](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.23035)) formalizes Adly, Ho, and Nguyen's accelerated inertial gradient algorithms with vanishing Tikhonov regularization in Lean 4.

## Our Verified Contribution

1. **Universal Tikhonov-Inertial Lyapunov Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Inertial Tikhonov Gradient Audit (Python `0/0/0`, `664745a6b1513fee`):** exact rational/integer audit.
