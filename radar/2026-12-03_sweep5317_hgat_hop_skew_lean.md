# Sweep #5317 — HGAT: Addressing Node Integration Skewness in Graph Neural Networks Using Hop-Wise Attention: Constructive Lean 4 Universal Hop-Wise Attention Normalization proving 1-hop `a1`, 2-hop `a2`, and 3-hop `a3` attention weights (`a1 + a2 + a3 = den`) over features capped by `mCap` (`h1 <= mCap`, `h2 <= mCap`, `h3 <= mCap`) keep aggregated representation bounded `a1 * h1 + a2 * h2 + a3 * h3 <= den * mCap` (`arXiv:2612.05389`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Abdullah Al Thaki, Syed Mumtahin Mahmud, Md Mahmudur Rahman, Md. Mosaddek Khan ([arXiv:2612.05389](https://arxiv.org/abs/2612.05389))
- **Contribution:** `contributions/2026-12-04_hgat-hop-skew-lean` (#5153)
- **Verification:** Python `0/0/0` (`e8e5311a14adfa30`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Hop-Wise Attention Normalization proving 1-hop `a1`, 2-hop `a2`, and 3-hop `a3` attention weights (`a1 + a2 + a3 = den`) over features capped by `mCap` (`h1 <= mCap`, `h2 <= mCap`, `h3 <= mCap`) keep aggregated representation bounded `a1 * h1 + a2 * h2 + a3 * h3 <= den * mCap` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (HGAT Hop-Wise Graph Attention 3-Hop Convex-Aggregation Bound) (`0/0/0`):** exact arithmetic audit (`e8e5311a14adfa30`).
