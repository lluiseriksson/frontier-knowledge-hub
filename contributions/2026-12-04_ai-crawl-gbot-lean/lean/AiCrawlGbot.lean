/-!
# Paired AI-Crawler vs Googlebot First-Fetch Latency Lag Bound (arXiv:2612.05157)
Original paper: Jens E. d'Hondt, Joe Walsh,
*How soon AI crawlers fetch new pages: a paired comparison with Googlebot*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Paired-Fetch Latency Ordering proving that when page publication time `tPub <= tGbot` and Googlebot arrives before AI crawler by `lag >= 1` (`tGbot + lag = tAi`), elapsed crawl delay strictly satisfies `tGbot - tPub < tAi - tPub`:
2. Zero-axiom `[]` `(tPub = 100, tGbot = 112, lag = 33, tAi = 145)` crawler-latency kernel.
-/

theorem ai_crawl_gbot (tPub tGbot lag tAi : Nat)
    (hPub : tPub ≤ tGbot) (hLag : tGbot + lag = tAi) (hPos : 1 ≤ lag) :
    tGbot - tPub < tAi - tPub ∧ tAi - tGbot = lag := by
  exact ⟨by omega, by omega⟩

theorem ai_crawl_kernel : 112 - 100 < 145 - 100 ∧ 145 - 112 = 33 := by
  exact ⟨by decide, rfl⟩

#print axioms ai_crawl_gbot
#print axioms ai_crawl_kernel
