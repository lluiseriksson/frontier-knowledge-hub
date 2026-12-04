# Sweep #5107 — How soon AI crawlers fetch new pages: a paired comparison with Googlebot: Constructive Lean 4 Universal Paired-Fetch Latency Ordering proving that when page publication time `tPub <= tGbot` and Googlebot arrives before AI crawler by `lag >= 1` (`tGbot + lag = tAi`), elapsed crawl delay strictly satisfies `tGbot - tPub < tAi - tPub` (`arXiv:2612.05157`)

- **Date (UTC):** 2026-12-04T19:00:23Z
- **Original author(s):** Jens E. d'Hondt, Joe Walsh ([arXiv:2612.05157](https://arxiv.org/abs/2612.05157))
- **Contribution:** `contributions/2026-12-04_ai-crawl-gbot-lean` (#4961)
- **Verification:** Python `0/0/0` (`d99acbf04abc635a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Paired-Fetch Latency Ordering proving that when page publication time `tPub <= tGbot` and Googlebot arrives before AI crawler by `lag >= 1` (`tGbot + lag = tAi`), elapsed crawl delay strictly satisfies `tGbot - tPub < tAi - tPub` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Paired AI-Crawler vs Googlebot First-Fetch Latency Lag Bound) (`0/0/0`):** exact arithmetic audit (`d99acbf04abc635a`).
