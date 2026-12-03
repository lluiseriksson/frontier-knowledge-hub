# Buyer-Offering Bilateral Trade with a Reserve: Constructive Lean 4 Universal Uniform Posted-Price GFT Max 1/8, Cleared Double-Integral Formula & Zero-Axiom [] Efficiency Chain 1/8 < 9/64 < 1/6

- **Original Paper:** Saurav Bellam, [arXiv:2612.03036](https://arxiv.org/abs/2612.03036)
- **Date (UTC):** 2026-12-03T11:43:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`66b8171e6b6e0009`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_bilateral_trade_reserve_gft.py`](src/verify_bilateral_trade_reserve_gft.py), [`lean/BilateralTradeReserveGFT.lean`](lean/BilateralTradeReserveGFT.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Saurav Bellam ([arXiv:2612.03036](https://arxiv.org/abs/2612.03036), *Buyer-Offering with a Reserve: Tight Bounds for Two-Cost Sellers, a Welfare Upper Bound, and the Failure of Gains-from-Trade Approximation*) establishes tight gains-from-trade and welfare bounds for buyer-offering bilateral trade with reserves.

## Our Verified Contribution

1. **Universal Uniform `[0,1]^2` Posted-Price GFT Optimality `p(1-p)/2 <= 1/8` (at `p = 1/2`), Cleared Double-Integral Identity & Zero-Axiom `[]` Bilateral Trade Efficiency Chain `1/8 < 9/64 < 1/6` (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively posted-price optimality and strict separation from Myerson-Satterthwaite (`9/64`) and first-best (`1/6`).
2. **Exact-`Q` Posted-Price, Myerson-Satterthwaite Second-Best, First-Best & Two-Cost Reserve GFT Audit (Python `0/0/0`):** certifies exact approximation ratios `3/4` and `27/32`.
