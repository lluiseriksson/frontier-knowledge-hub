# formal-papers-2026: Splitting Proximal Point Algorithms for Prox-Convex Sums (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing de Brito-Lara-Tran), [github:google-deepmind/formal-papers-2026/2601.06970](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06970)
- **Date (UTC):** 2026-12-09T09:37:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0f25bea5dfe1fec7`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_prox_convex_split.py`](src/verify_gdm_prox_convex_split.py), [`lean/GdmProxConvexSplit.lean`](lean/GdmProxConvexSplit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.06970](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.06970)) formalizes de Brito, Lara, and Tran Van Thang's proximal point splitting for prox-convex functions in Lean 4.

## Our Verified Contribution

1. **Universal Proximal Lyapunov Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Prox-Convex Splitting Audit (Python `0/0/0`, `0f25bea5dfe1fec7`):** exact-Q/integer verification.
