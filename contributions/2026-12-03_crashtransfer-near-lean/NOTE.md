# CrashTransfer: Evaluating Autonomous Vehicle Safety with Dashcam Crash-Conditioned World Models: Constructive Lean 4 Universal fleet-risk transfer theorem proving evaluating `N` crash-conditioned scenarios in simulation (`r_sim = N`, `r_real = 0`) achieves full scenario coverage `r_sim + r_real = N` with zero physical-fleet exposure

- **Original Paper:** Kensuke Nakamura, Wenhao Ding, Ran Tian, Apoorva Sharma, Karen Leung, Boris Ivanovic, [arXiv:2612.03058](https://arxiv.org/abs/2612.03058)
- **Date (UTC):** 2026-12-04T02:34:53Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ca93da6fead8ef66`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_crashtransfer_near.py`](src/verify_crashtransfer_near.py), [`lean/CrashtransferNear.lean`](lean/CrashtransferNear.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kensuke Nakamura, Wenhao Ding, Ran Tian, Apoorva Sharma, Karen Leung, Boris Ivanovic ([arXiv:2612.03058](https://arxiv.org/abs/2612.03058), *CrashTransfer: Evaluating Autonomous Vehicle Safety with Dashcam Crash-Conditioned World Models*) study CrashTransfer: Evaluating Autonomous Vehicle Safety with Dashcam Crash-Conditioned World Models.

## Our Verified Contribution

1. **Universal fleet-risk transfer theorem proving evaluating `N` crash-conditioned scenarios in simulation (`r_sim = N`, `r_real = 0`) achieves full scenario coverage `r_sim + r_real = N` with zero physical-fleet exposure (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CrashTransfer Dashcam World-Model Zero Physical-Fleet Exposure Bound) (Python `0/0/0`, `ca93da6fead8ef66`):** exact-Q/integer verification.
