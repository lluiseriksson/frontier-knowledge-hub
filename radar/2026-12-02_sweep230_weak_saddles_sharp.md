# Radar Sweep #230 — Zero-Sum Weak Saddles: Exact Row-Set IFF Characterization, Direct-Sum Additivity, Ordinal-Minimax Separation & Constructive BBFH Hypergraph Bijection (`arXiv:2611.41309`)

- **Date (UTC):** 2026-12-02
- **Contribution:** `#208` ([`contributions/2026-12-02_weak_saddles_sharp/NOTE.md`](../contributions/2026-12-02_weak_saddles_sharp/NOTE.md))
- **Opportunity ID:** `OPP-2026-12-02-254`
- **Target Paper:** Felix Brandt, Markus Brill, Warut Suksompong, *"The Computational Complexity of Weak Saddles in Zero-Sum Games"* (`arXiv:2611.41309`)
- **Verification:** `python -W error contributions/2026-12-02_weak_saddles_sharp/src/verify_weak_saddles_sharp.py` -> `OVERALL: ALL PASS` (SHA-256 `dd5b6a0bcdcbc7f5bff0d04bfc904ee4a99bac11fc7ca664db150e60df0704a8`)
- **Lean 4.36.0:** `lean -DwarningAsError=true contributions/2026-12-02_weak_saddles_sharp/lean/WeakSaddlesSharp.lean` -> `EXIT=0` (**`14/14` theorems**, `4/14` 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**; unbroken **`814/814`** streak!)

## Key Advances Delivered
1. **Exact Row-Set IFF Characterization of $B_\varphi$ & UNSAT Separation:** Completes `thm:bin` (`40/40` random SAT + Fig 1 verified) via pairwise-disjoint falsified-literal transversals, and proves via the Zero-Covering Lemma that UNSAT formulas can have $\tau(\mathcal{H}_\varphi) = 3 < 4 = c^*(B_\varphi)$.
2. **Exact Direct-Sum $\oplus_1$ Additivity Theorem:** $\mathcal{WS}(A_1 \oplus_1 A_2) = \mathcal{WS}(A_1) \times \mathcal{WS}(A_2)$ with exact $(r^*, c^*)$ additivity and multiplicative saddle count.
3. **Ordinal-Minimax Failure & Unbounded Gap for BBFH Weak Saddles:** $4 \times 4$ win-lose `A_k3p` disproves interchangeability & equivalence; `Diamond+v` disproves total-size invariance (`6 != 7`); star family $G_{K_{1,t}}^{\mathrm{BBFH}}$ proves unbounded column-size gap `3` vs `t+2`.
4. **Constructive Resolution of BBFH Encoding (Line 49 of `2611.41309`):** 4-value trap game $G_{\mathcal{H}}^{\mathrm{BBFH}}$ achieves an **exact 1-to-1 bijection** between BBFH weak saddles and inclusion-minimal hitting sets of any hypergraph $\mathcal{H}$ (`0` junk saddles; $\min(|R|+|C|) = 4 + \tau(G) = 4 + n - \alpha(G)$ on graphs; $= 4 + n \iff \varphi$ SAT on CNFs), plus pure win-lose $\{0, 1\}$ game $B_\varphi^{\mathrm{BBFH}}$ with exact $5n+4$ bijection with SAT!
