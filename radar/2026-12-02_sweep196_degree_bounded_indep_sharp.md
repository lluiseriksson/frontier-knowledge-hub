# Frontier Radar — Sweep #196: Independent Sets in Degree-Bounded Graphs (`arXiv:2611.41156`)

- **Date:** 2026-12-02 (UTC)
- **Paper:** István Tomon, *"Independent sets in degree-bounded graphs"* (`arXiv:2611.41156`)
- **Contribution:** #181 (`contributions/2026-12-02_degree_bounded_indep_sharp/`)
- **Opportunity ID:** `OPP-2026-12-02-220`
- **Status:** `RESOLVED_VERIFIED_LEAN_ZERO_CLASSICAL` (Zero-float exact-$\mathbb{Z}/\mathbb{Q}$ verifier `OVERALL: ALL PASS`, SHA-256 `f4a2dc6ee9a8107b...`; Lean 4.36.0 `12/12` theorems, `5/12` zero-axiom, `0 Classical.choice`, `2.30s` — **653/653 milestone!**).

## Key Breakthroughs Delivered

1. **4x Degree-Bound Collapse (Lemma 4.1):** Sharp lonely-tail $X_J \le (1 + \frac{1}{t_1-1})(|S|+|T|)$ + balanced Vandermonde/AM-GM union bound ($\alpha > \kappa/(\kappa-1)$) cut $\db(G)$ from **$28 \to < 9$** on Tomon's unchanged $\kappa=2$ graph, **$< 8$** ($\kappa=3$), and **$< 7$** ($\kappa=6$, approaching $6+\varepsilon$).
2. **4x Anticomplete-Pair Sharpening (Lemma 4.2):** Level-$r$ block disjointness ($\alpha_r + \beta_r \le 1$) + AM-GM ($\alpha_1 + \beta_1 \ge 2\sqrt{\alpha\beta}$) tighten $|X||Y| \le 4n^2/r$ to **$|X||Y| < n^2/r$** for all $r \ge 2$ (`< 2n^2/(r-1)` unchanged).
3. **Lemma 3.2 Tightening:** Shrinks anticomplete pairs from $O(n^{1-c/3}\log n)$ to **$O(n^{1-c/2}\log n)$** at identical $\db(G) \le 6$, and **$O(n^{1-\frac{k_2-1}{k_2}c}\log n)$** at $\db(G) \le 2(k_2+1)$.
4. **Super-Exponential LP-Duality Constant Collapses (Lemmas 5.4 & 6.4):** Exact Binomial Theorem eliminates $k^k$ from Lemma 5.4 ($16(4k)^k \to 4\cdot 6^k$ and $12\cdot 5^k$, $1.43\times 10^9\times$ at $k=10$) and replaces $c_1 = \frac{1}{4k^{k+1}}$ by absolute constant $c_1 = 1/8$ in Lemma 6.4 ($\frac{1}{2}(1000k)^k k^{k+1} \to (512+2k)^k$, **$2.75\times 10^{23}\times$** at $k=10$!).
