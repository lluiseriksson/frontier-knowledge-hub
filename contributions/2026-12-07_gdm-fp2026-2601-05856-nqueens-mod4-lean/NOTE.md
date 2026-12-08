# formal-papers-2026: n-Queens Solution Count Q(n) Divisible by 4 (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Hugo Nielsen), [github:google-deepmind/formal-papers-2026/2601.05856](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.05856)
- **Date (UTC):** 2026-12-08T04:03:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4ea670c3b74f68f0`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_nqueens_mod4.py`](src/verify_gdm_nqueens_mod4.py), [`lean/GdmNqueensMod4.lean`](lean/GdmNqueensMod4.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.05856](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.05856)) formalizes Hugo Nielsen's theorem that 4 divides Q(n) for all n >= 6 in Lean 4.

## Our Verified Contribution

1. **Universal D_4 Orbit-Mod-4 Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q n-Queens Mod-4 Divisibility Audit (Python `0/0/0`, `4ea670c3b74f68f0`):** exact-Q/integer verification.
