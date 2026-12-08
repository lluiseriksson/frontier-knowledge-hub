# formal-papers-2026: Lyapunov Spectrum for Schneider Map on pZ_p (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Alvarado & Arevalo-Hurtado), [github:google-deepmind/formal-papers-2026/2601.05915](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.05915)
- **Date (UTC):** 2026-12-08T04:03:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eb23a3763be14f3e`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_schneider_padic_lyap.py`](src/verify_gdm_schneider_padic_lyap.py), [`lean/GdmSchneiderPadicLyap.lean`](lean/GdmSchneiderPadicLyap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.05915](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.05915)) formalizes Matias Alvarado and Nicolas Arevalo-Hurtado's non-Archimedean Lyapunov spectrum for the Schneider map on pZ_p in Lean 4.

## Our Verified Contribution

1. **Universal Non-Archimedean Cylinder Expansion Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q p-Adic Schneider Map Audit (Python `0/0/0`, `eb23a3763be14f3e`):** exact-Q/integer verification.
