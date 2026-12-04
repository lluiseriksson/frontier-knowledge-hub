# Sweep #5191 — Gem-Induced-Minor-Free Graphs & Tight Clique-Width 5 (`arXiv:2612.05586`, Cycle #380)

- **Date:** 2026-12-04
- **Paper:** *The structure of Gem-induced-minor-free graphs*, `arXiv:2612.05586` (`math.CO`)
- **Contribution:** [#5045 — `contributions/2026-12-04_gem_induced_minor_free/NOTE.md`](../contributions/2026-12-04_gem_induced_minor_free/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5216` | **Lemma ID:** `LEM-2026-12-04-333315740`
- **Verification:** **CLEAN PASS** — Exhaustive exact induced-minor vs Algorithm-1 check (1,024 n=5 + 156 n=6 classes) + 5-expr AST reconstruction of Prism+leaves witness Q (SHA-256 `a53465f8b3fe9dcead5b7c57b4be1d99390e9e3de5a49c87e9be8fc64c3c3b6a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified bit-for-bit equivalence between exact connected-bag Gem induced-minor search and Theorem 1 / Algorithm 1 structural classifier across all 1,024 n=5 graphs, all 156 n=6 isomorphism classes, and n=7..10 thick+thin separator witnesses.
- Verified degree<=2 edge contraction preservation (Lemma 3.4) across all eligible edges of the 156 n=6 classes and confirmed Gem's two degree-2 vertices are non-adjacent.
- Executed constructive clique-width AST 4-expression for the 6-vertex Prism and explicit 5-expression reconstructing the 12-vertex, 15-edge tight witness Q (Prism + 6 pendant leaves, cw(Q)=5) bit-for-bit, alongside a 20-theorem constructive Lean 4.36.0 proof.
