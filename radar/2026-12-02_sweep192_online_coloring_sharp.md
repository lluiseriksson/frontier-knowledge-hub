# Frontier Radar — Sweep #192: Online Coloring $k$-Colorable Graphs (`arXiv:2611.39505`)

- **Date:** 2026-12-02 (UTC)
- **Paper:** Xin Li & Yaqiao Li, *"New stronger bounds for online coloring $k$-colorable graphs"* (`arXiv:2611.39505`)
- **Contribution:** #179 (`contributions/2026-12-02_online_coloring_sharp/`)
- **Opportunity ID:** `OPP-2026-12-02-216`
- **Status:** `RESOLVED_VERIFIED_LEAN_ZERO_CLASSICAL` (Zero-float exact-$\mathbb{Z}/\mathbb{Q}$ verifier `OVERALL: ALL PASS`, SHA-256 `cca7d45c33f4f1cc...`; Lean 4.36.0 `12/12` theorems, `7/12` zero-axiom, `0 Classical.choice`, `1.94s`).

## Key Breakthroughs Delivered

1. **Clique-Seed Acceleration (Lemma 5.4):** One-step Lemma 5.3 + 5.4 upgrade cuts $5\log_2(Q)/Q$ to $< \frac{7}{4}\log_2(Q)/Q$ for all $Q \ge 2^{19}$ ($2.857\times$ unconditional, $5.0\times$ asymptotic); exact 0/1/2-step integer chain lowers threshold $128\times$ ($1024 \to 8$, $2.69\times$ gain at $1024$, $3.18\times$ at $24310$).
2. **Large-$k$ Lower-Bound Constant Collapse (Theorem 3):** Zero-loss reserve denominator ($d + r + 1 \le k/t$ for all $k \ge 24311$) + $Q = \lceil k^{4/3}\rceil$ + strict convexity on $\theta = 2^{\lfloor\log_2 k\rfloor}/k \in [1/2, 1]$ slashes $41/4 = 10.25$ down to **$27/4 = 6.75$ for ALL $k \ge 12$** ($29/4$ for $k \ge 9$, $31/4$ for ALL $k \ge 4$) and exact minimax limit **$4 + o(1)$** asymptotically ($-6.25$ units!).
3. **All Six Small-Palette Exponents Tightened ($k = 3,\dots,8$):** Restoring 135 discarded `(above_a=4, below_b=4)` traces on $I(2^{[4]})$ boosts $q_4: 140 \to 469$ ($3.35\times$); new 3-rank $(1,1)+(0,0)$ family on $2^{[8]}$ boosts $q_8: 1540 \to 2828$ ($1.836\times$); full zero-float fixed-point bootstrap upgrades $(b_3,\dots,b_8)$ from $(18/89, 5/17, 7/20, 154/383, 17/39, 6/13)$ to **$(35/173, 43/146, 53/151, 56/139, 38/87, 61/132)$** (all 6 strictly beating even the paper's unrounded 4-decimal references!).
4. **Exact Minimax Sparse Selector Constant (Lemma 2.1):** Proves $1/4$ is the exact distribution-free minimax constant of the Martinsson–Steiner triangle-free core ($4.0\times$ over $1/16$, matching 2-point lower envelope) and $64/11 \approx 5.818\times$ combined thinning boost.
