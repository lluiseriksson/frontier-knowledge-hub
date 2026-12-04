# Synchro: Learning a Unified Video World Model with View-Time Autoregression: Constructive Lean 4 Universal view-time context-budget identity proving a `w`-chunk sliding window across `v` views (`w <= t`) saves exact `v * (t - w)` context chunks (`v*w + v*(t - w) = v*t`)

- **Original Paper:** Zun Wang, Yicong Hong, Chongjian Ge, Jialu Li, Sihui Ji, Yidong Huang, [arXiv:2612.04228](https://arxiv.org/abs/2612.04228)
- **Date (UTC):** 2026-12-04T02:34:19Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ab54234a29d5648f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_synchro_viewtime_ctx.py`](src/verify_synchro_viewtime_ctx.py), [`lean/SynchroViewtimeCtx.lean`](lean/SynchroViewtimeCtx.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zun Wang, Yicong Hong, Chongjian Ge, Jialu Li, Sihui Ji, Yidong Huang ([arXiv:2612.04228](https://arxiv.org/abs/2612.04228), *Synchro: Learning a Unified Video World Model with View-Time Autoregression*) study Synchro: Learning a Unified Video World Model with View-Time Autoregression.

## Our Verified Contribution

1. **Universal view-time context-budget identity proving a `w`-chunk sliding window across `v` views (`w <= t`) saves exact `v * (t - w)` context chunks (`v*w + v*(t - w) = v*t`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Synchro View-Time Autoregression Bounded Context-Window Conservation) (Python `0/0/0`, `ab54234a29d5648f`):** exact-Q/integer verification.
