# formal-papers-2026: Lyapunov Initialization and Limit Theorems for Deep Leaky ReLU (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Kogler-Schwarz-Kittle), [github:google-deepmind/formal-papers-2026/2602.10949](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10949)
- **Date (UTC):** 2026-12-17T18:54:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`60f4934622aff9b6`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_lyapunov_init_leaky_relu.py`](src/verify_gdm_lyapunov_init_leaky_relu.py), [`lean/GdmLyapunovInitLeakyRelu.lean`](lean/GdmLyapunovInitLeakyRelu.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.10949](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.10949)) formalizes Kogler, Schwarz, and Kittle's Lyapunov initialization and limit theorems for deep Leaky ReLU networks in Lean 4.

## Our Verified Contribution

1. **Universal Depth-Lyapunov Scaling Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Lyapunov Init Leaky ReLU Audit (Python `0/0/0`, `60f4934622aff9b6`):** exact rational/integer audit.
