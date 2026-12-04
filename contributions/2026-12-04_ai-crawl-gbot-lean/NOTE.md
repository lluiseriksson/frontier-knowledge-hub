# How soon AI crawlers fetch new pages: a paired comparison with Googlebot: Constructive Lean 4 Universal Paired-Fetch Latency Ordering proving that when page publication time `tPub <= tGbot` and Googlebot arrives before AI crawler by `lag >= 1` (`tGbot + lag = tAi`), elapsed crawl delay strictly satisfies `tGbot - tPub < tAi - tPub`

- **Original Paper:** Jens E. d'Hondt, Joe Walsh, [arXiv:2612.05157](https://arxiv.org/abs/2612.05157)
- **Date (UTC):** 2026-12-04T19:00:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d99acbf04abc635a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ai_crawl_gbot.py`](src/verify_ai_crawl_gbot.py), [`lean/AiCrawlGbot.lean`](lean/AiCrawlGbot.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jens E. d'Hondt, Joe Walsh ([arXiv:2612.05157](https://arxiv.org/abs/2612.05157), *How soon AI crawlers fetch new pages: a paired comparison with Googlebot*) study How soon AI crawlers fetch new pages: a paired comparison with Googlebot.

## Our Verified Contribution

1. **Universal Paired-Fetch Latency Ordering proving that when page publication time `tPub <= tGbot` and Googlebot arrives before AI crawler by `lag >= 1` (`tGbot + lag = tAi`), elapsed crawl delay strictly satisfies `tGbot - tPub < tAi - tPub` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Paired AI-Crawler vs Googlebot First-Fetch Latency Lag Bound) (Python `0/0/0`, `d99acbf04abc635a`):** exact-Q/integer verification.
