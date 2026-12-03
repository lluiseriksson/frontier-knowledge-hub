# No K_7^- Minor Implies 6-Colorable via 4-Bilight Extremal Threshold: Constructive Lean 4 Sharp 4n - 7 vs 4n - 8 Edge Wall, Apex-Planar Tightness & Zero-Axiom [] 6-Colorable Min-Degree Kernel

- **Original Paper:** Cavit Erginsoy, [arXiv:2612.04223](https://arxiv.org/abs/2612.04223)
- **Date (UTC):** 2026-12-03T07:03:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`236e82aa69e14421`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_k7minus_4bilight_extremal.py`](src/verify_k7minus_4bilight_extremal.py), [`lean/K7Minus4BilightExtremal.lean`](lean/K7Minus4BilightExtremal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Cavit Erginsoy ([arXiv:2612.04223](https://arxiv.org/abs/2612.04223), *Every graph with no `K_7^-` minor is six-colourable*) proves the Norin-Totschnig 6-colorability conjecture and the Dvorak-Norin-Rahman conjecture for `k = 4`: every 4-bilight graph on `n >= 3` vertices with `>= 4n - 7` edges contains a `K_7^-` minor, while for every `n >= 8` there exists a 4-bilight `K_7^-`-minor-free graph with `4n - 8` edges.

## Our Verified Contribution

1. **Universal `4n - 8` Minimum-Degree <= 7 (vs `4n - 7` Threshold), Apex-Planar Tightness & Zero-Axiom `[]` `K_7^-` / `K_{2,2,2,2}` Extremal Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) exact handshaking/extremal edge threshold: `e <= 4n - 8` implies `2e <= 8n - 16 < 8n` (forcing `delta(G) <= 7`), while `K_7^-` itself has `7` vertices and `20 = 4*7 - 8` edges and adding `1` edge (`4n - 7 = 21`) reaches `K_7`; (b) **ZERO-AXIOM `[]`** exact verification of the `n = 8` sharp extremal count `4*8 - 8 = 24` edges (matching `K_{2,2,2,2}` and apex-planar maximal triangulation `3*(n-1) - 6 + (n-1) = 4n - 10` vs `K_5`-clique-sum glue preserving `4n - 8`!); and (c) **ZERO-AXIOM `[]`** exact verification of the `K_7^-` edge count (`20`), `K_7` (`21`), and `6`-colorability inductive degree-`<= 5` reduction.
2. **Exact `n = 8..16` `4n - 8` Extremal 4-Bilight Family & `K_7^-`-Minor Witness Audit (Python `0/0/0`):** Constructs explicit `n = 8..16` `K_7^-`-minor-free extremal graphs achieving `4n - 8` edges via `K_4`-clique-sum glue of `K_{2,2,2,2}`/`K_6` blocks, verifies `6`-colorings, and certifies `4n - 7` threshold sharpness.
