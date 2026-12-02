# Sweep #202 — `arXiv:2611.41020` (CAOH General-Sum Games: 162× Self-Play Regret Collapse, 38× Unchanged-Algo Collapse & 2.37×–2.74× Adversarial Sharpening)

- **Date:** 2026-12-02 | **Contribution:** #183 | **Opportunity:** `OPP-2026-12-02-226`
- **Paper:** Junsoo Ha & Haipeng Luo, *Cautiously Adaptive Optimistic Hedge in General-Sum Games* (COLT 2026, `arXiv:2611.41020`, `cs.GT`)
- **Artifact:** [`contributions/2026-12-02_caoh_regret_sharp/NOTE.md`](../contributions/2026-12-02_caoh_regret_sharp/NOTE.md)

## Key Unconditional Breakthroughs
1. **Sharp varentropy logit-rescaling (`lem:rescaling`):** Elementary 3-line shift proof gives $\Var_u(-\log u) \le \frac{1}{4}(\log k)^2 + \frac{1}{e}\log k + \frac{4}{e^2}$ $\implies$ `> 6.25×` tighter at $k=2$ and exact `8×` tighter asymptotically.
2. **`162.14×` unconditional self-play collapse (Theorem 2a):** With $\Lambda_d = 6\log d, \beta = 20\sqrt{n}$ (`6.4×` larger learning rate than `128\sqrt{n}`), external regret drops from **$5120\sqrt{n}\log d$** to **$31.5765\sqrt{n}\log d < 32\sqrt{n}\log d$** for ALL $n \ge 1, d \ge 2$!
3. **`38.15×` free collapse on UNCHANGED Ha–Luo CAOH (Theorem 3):** Keeping Ha & Luo's exact parameters ($\Lambda_d = 16(1+\log d), \beta = 128\sqrt{n}$), our analysis alone cuts `5120 -> 134.1928 < 135`.
4. **`2.37×`–`2.74×` tighter adversarial regret + `40.96×` earlier horizon (Theorem 4):** Main CAOH achieves $R_i^T \le 3.7933\sqrt{T\log d}$ (asymp. `3.1464`) for $T \ge 400n\log d$ (vs `9`/`8` for $T \ge 16384n\log d$); Low-Adv CAOH ($\Lambda_d = 4\log d, \beta = 22\sqrt{n}$) achieves `3.4879` (asymp. `2.9132 < 3`) alongside `33.3410\sqrt{n}\log d` (`153.56×` self-play collapse).
5. **Verification:** Zero-float exact-$\mathbb{Q}$ Python verifier (`OVERALL: ALL PASS`, SHA-256 `61ef38e8514f1033ee95f391f3eeb008178f7b970428b42b981fb8e08844f6ae`) + Lean 4.36.0 (`13/13` theorems, `3/13` 0-axiom, `0 sorry`, `0 warnings`, `0 Classical.choice`).
