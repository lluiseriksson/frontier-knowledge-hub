# Sweep #271 — The Nikodym Set Problem over Finite Fields (`arXiv:2612.02415`)

- **Date (UTC):** 2026-12-02T08:20:39Z
- **Original authors:** Ting-Wei Chao, Zach Hunter, Cosmin Pohoata, Hung-Hsun Hans Yu & Shengtong Zhang ([arXiv:2612.02415](https://arxiv.org/abs/2612.02415))
- **Contribution:** `contributions/2026-12-02_nikodym-finite-fields-exponent-duality-zsqrt3-matching-and-sharpened-young-tail` (#250)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 94ab6cdde5c55a24`; Lean 4.36.0 `5/5`, `0 Classical.choice`, `2` axiom-free):**
  - Universal proof for all $d \ge 2$ of upper/lower Nikodym exponent duality: $\alpha_d = d - 2^{1-d}$ simultaneously solves the Bézout cutting recursion $\alpha_{d-1} + (d+1) = 2\alpha_d$, every mixed-digit cap $2^{i-d} + \sum_{j=i}^{d-1} 2^{j-d} = 1$, and the total digit sum $(d-1) + \sum_{i=1}^{d-1} 2^{i-d} = \alpha_d$.
  - Sharpening of line 818 Young tail bound: proves $|2D\delta\tau' + \tau'^2 - \tau^2| \le \frac{1}{2}D^2\delta^2 + 3\tau'^2 + \tau^2$ (vs paper's $4\tau'^2 + \tau^2$), tightening the trace contradiction from $5/(8h)$ to $1/(2h) < 1$.
  - Concrete Szőnyi matchings on $\mathbb{F}_{13}^2.. \mathbb{F}_{37}^2$, explicit totally-real $\mathbb{Z}[\sqrt{3}] \to \mathbb{F}_{193}$ ($14^2 \equiv 3$) product matching, Proposition 3.2 Legendre pigeonhole, and Lemma 2.7 Hilbert-growth identity (plus gentle typo audit at lines 370 & 538).
