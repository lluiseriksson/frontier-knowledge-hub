# Sweep #436 — Optimality of FirstFit & CBIP Online Coloring in the Random Order Model: Complete Constructive Lean 4 Proofs of lem:witness, lem:bip-palette & thm:bipartite (`arXiv:2612.00702`)

- **Date (UTC):** 2026-12-02T21:09:27Z
- **Original author(s):** Yuechuan Xu ([arXiv:2612.00702](https://arxiv.org/abs/2612.00702))
- **Contribution:** `contributions/2026-12-02_firstfit-cbip-random-order-witness-bipartite-palette-and-perm-audit-lean` (#419)
- **Verification:** Python `0/0/0` (`374049fb07c0dff1`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Complete Constructive Lean 4 Proofs (`4/4`, `0 Classical.choice`):** proves the directed-witness upper bound `C_FF <= (d + 1) * L` (`lem:witness`) via a finite-list pigeonhole step, the two-case bipartite palette bound (`lem:bip-palette`), and the exact geometric arrival-order identity (`thm:bipartite`).
  - **Exhaustive Random-Order Permutation & Sharpness Audit:** verifies exact FirstFit color counts across `2,160` exhaustive arrival permutations and constructs matching `d = 1..4` sharpness witnesses attaining `(d + 1) * L` in pure-`Q` (`0/0/0`).
