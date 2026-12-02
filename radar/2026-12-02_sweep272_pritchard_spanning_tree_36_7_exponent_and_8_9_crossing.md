# Sweep #272 — Removing Spanning Trees Better Than Nash-Williams / Pritchard's Conjecture (`arXiv:2612.02321`)

- **Date (UTC):** 2026-12-02T08:20:39Z
- **Original authors:** Nathan Klein, Neil Olver & Zi Song Yeoh ([arXiv:2612.02321](https://arxiv.org/abs/2612.02321))
- **Contribution:** `contributions/2026-12-02_pritchard-spanning-tree-sharp-36-7-exponent-8-9-crossing-and-tree-packing` (#251)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 8a185ad11aef0c8f`; Lean 4.36.0 `5/5`, `0 Classical.choice`, `1` axiom-free):**
  - **Author-notifiable nearly $2\times$ geometric exponent tightening (Theorem 3.1, line 489):** proves $4\sum_{j=0}^{s-1} \eta_j^{-2} = \frac{36}{7}(1 - (9/16)^s)\eta_s^{-2} < \frac{36}{7}\eta_s^{-2}$ (vs paper's $10\eta_s^{-2}$ + off-by-1 index shift `j=1..s`), tightening the Pritchard constant from $\sqrt{20/\log_{44} k}$ to $\sqrt{72/(7\log_{44} k)}$.
  - **Author-notifiable sharp threshold extension (lines 679–683):** extends the elementary disjoint-crossing bound $x \le 2$ from $\varepsilon < 4/5$ to sharp $\varepsilon < 8/9$ (with exact critical equality at $\varepsilon = 8/9$; plus gentle line-675 `n` -> `\eps` typo audit).
  - Universal tree-packing clique bound $l \le 4/(3\varepsilon)$, Davies' circle-graph bound $112/9 < 13$, thin-tree averaging connectivity boost, and exact $K_4$ packing witness.
