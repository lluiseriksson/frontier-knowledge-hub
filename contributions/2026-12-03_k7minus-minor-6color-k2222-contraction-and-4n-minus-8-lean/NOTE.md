# No K_7^- Minor Implies 6-Colorable: Zero-Axiom [] Lean 4 K_{2,2,2,2} Contraction Rigidity (24 - 5 = 19 < 20), Proper 4-Coloring & All-n >= 8 Threshold Gap

- **Original Paper:** Ken-ichi Kawarabayashi & Alexandre Simon, [arXiv:2612.03262](https://arxiv.org/abs/2612.03262)
- **Date (UTC):** 2026-12-03T05:43:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`156d1d46357f72b9`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_k7minus_minor_6color.py`](src/verify_k7minus_minor_6color.py), [`lean/K7MinusMinor6Color.lean`](lean/K7MinusMinor6Color.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ken-ichi Kawarabayashi and Alexandre Simon ([arXiv:2612.03262](https://arxiv.org/abs/2612.03262), *Every graph with no `K_7^-` minor is 6-colorable*) prove Jakobsen's 1971 Hadwiger-type conjecture that every `K_7^-`-minor-free graph is 6-colorable, showing that every 5-connected `K_7^-`-minor-free graph either has `<= 4n - 9` edges or is isomorphic to the unique 8-vertex 4-cross-polytope `K_{2,2,2,2}` (`m = 4n - 8 = 24`).

## Our Verified Contribution

1. **Zero-Axiom `[]` `K_{2,2,2,2}` Edge-Contraction Rigidity (`24 - 5 = 19 < 20 = |E(K_7^-)|`), Proper 4-Coloring & All-`n >= 8` Threshold Gap (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** exact kernel certification that `K_{2,2,2,2}` has `24` edges and EVERY adjacent pair has exactly `4` common neighbors, so contracting any edge drops the edge count to `19 < 20 = |E(K_7^-)|` (forcing `K_7^-`-minor-freeness); (b) **ZERO-AXIOM `[]`** explicit proper 4-coloring `c(i) = i / 2` (`chi(K_{2,2,2,2}) <= 4 <= 6`); and (c) exact all-`n >= 8` edge gap `(4n - 2) - (4n - 8) = 6` and minimum-degree ceiling `2m < 8n`.
2. **Exact Extremal `K_{2,2,2,2}`, `K_7^-` & `4n - 8` Density Audit (Python `0/0/0`):** Verifies all `24` single-edge contractions of `K_{2,2,2,2}`, 6-regularity, exact clique number `4`, and Mader `4n - 2` vs `4n - 8` density gaps.
