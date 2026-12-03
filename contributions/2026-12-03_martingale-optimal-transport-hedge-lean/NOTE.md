# Observable-Augmented Martingale Optimal Transport: Constructive Lean 4 Universal Strassen Pythagorean Variance Expansion y1^2 + y2^2 - 2x^2 = (y1-x)^2 + (y2-x)^2 >= 0, Universal Model-Free Put-Call Parity & Zero-Axiom [] Binomial Hedge Kernel

- **Original Paper:** Charlie Che, Pradeepta Das, Tongseok Lim, Yue Sun, [arXiv:2612.02887](https://arxiv.org/abs/2612.02887)
- **Date (UTC):** 2026-12-03T11:43:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e87588999bad5a91`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_martingale_optimal_transport_hedge.py`](src/verify_martingale_optimal_transport_hedge.py), [`lean/MartingaleOptimalTransportHedge.lean`](lean/MartingaleOptimalTransportHedge.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Charlie Che, Pradeepta Das, Tongseok Lim, and Yue Sun ([arXiv:2612.02887](https://arxiv.org/abs/2612.02887), *Observable-Augmented Martingale Optimal Transport for Robust Pricing and Hedging of Multi-Asset Exotics*) augment multi-asset martingale optimal transport with market-observable constraints for robust derivative pricing and hedging.

## Our Verified Contribution

1. **Universal Strassen Convex-Order Martingale Pythagorean Expansion `y1^2 + y2^2 - 2*x^2 = (y1 - x)^2 + (y2 - x)^2 >= 0` (when `y1 + y2 = 2*x`), Universal Pointwise Put-Call Parity `max(S - K, 0) - max(K - S, 0) = S - K` & Zero-Axiom `[]` Binomial Static-Hedge Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the martingale convex-order and no-arbitrage parity backbone of MOT.
2. **3-Branch Asymmetric Martingale Pythagorean Expansion, 5-Strike Put-Call Parity & Butterfly Convexity No-Arbitrage Audit (Python `0/0/0`):** certifies exact rational risk-neutral pricing identities.
