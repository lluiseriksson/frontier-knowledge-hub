# Sweep #155 — Bounded-Deletion Spanning Trees: Sharp `>3/16` Isolation, $q^*=1$ Global Optimality & $2\times$–$4\times$ Deterministic Lower Bounds (`arXiv:2611.41602`)

- **Date:** 2026-12-01
- **Target Paper:** Tsun-Ming Cheung, Yu Hsiang, Shang-En Huang, Peng-Ting Lin, & Meng-Tsung Tsai, *"Space-Optimal Spanning Tree Algorithms in Bounded-Deletion Streams"* (`arXiv:2611.41602`, `cs.DS`).
- **Contribution Folder:** `contributions/2026-12-01_bounded_deletion_spanning_tree_space_constants_sharp/`
- **Opportunity ID:** `OPP-2026-12-01-178`

## Key Results Verified
1. **`> 3/16` Pairwise Isolation & Universal Global Optimality of $q_s^* = q_m^* = 1$:** Proved $sp(1-(s-1)p) > 3/16$ (vs `1/8`, $1.5\times$ sharper) and the universal calculus-free inequality $2(b+a)^q < 2^q(b^q+a^q)$ for all $0<a<b, q\ge 2$, proving single-copy contraction rounds strictly dominate parallel copies at equal space and collapsing `thm:rand-upper` small-cut copies by **`17.04×`** (`120c → 7.04c`), `thm:high-prob-upper` small-cut copies by **`11.36×`** (`80(B+2) → 7.04(B+2)`), and historical forests by **`4.54×`** (`32(B+2) → 7.04(B+2)`).
2. **`2×` Sparse & `4×` Dense Deterministic Lower Bound Upgrade:** Unrestricted $r$-out-regular bipartite encoding $|\mathcal{Q}^*|=\binom{b}{r}^a$ (same Bob decoder!) beats $(t!)^{r^2}$ by **`4.00×`** dense (`n^2/4` vs `n^2/16`; `3.85×` at $n=201$) and **`2.00×`** sparse (`1.90×` at $n=1001, k=4$).
3. **Connected-Backbone $K+1$ Bound, Live 140-Step Stream Cert & $\mathbb{F}_{1009}$ Decoder:** Proved $K+1$ active components (vs $2K$), Nagamochi–Ibaraki $(k+1)$-forest certificate (`73` stored edges, exact component match), and exact $\mathbb{F}_{1009}$ singleton decoding (`72/72`).

## Verification Artifacts
- Python verifier (`python -W error`, zero-float): `verify_bounded_deletion_st_sharp.py` -> `OVERALL: ALL PASS`, SHA-256 `a03abadf85ae81bf223e0f9f360b9816ffc3533e84f78c7769bc23aa33351bea`.
- Lean 4.36.0 (`-DwarningAsError=true`): `BoundedDeletionSTSharp.lean` -> `EXIT 0` (`1.79s`), `7/7` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1/7` 0-axiom).
