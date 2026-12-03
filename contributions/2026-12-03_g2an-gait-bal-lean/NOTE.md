# G2AN: Wasserstein generative adversarial networks with multi-conditional classification for gait signals in extreme data scarcity: Constructive Lean 4 Universal minority-class WGAN rebalancing theorem (`nmin < nmaj`, `nsyn = nmaj - nmin`)

- **Original Paper:** Thomas Gosney, Marios Impraimakis, [arXiv:2612.03846](https://arxiv.org/abs/2612.03846)
- **Date (UTC):** 2026-12-03T22:41:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`28d996c7290b19e8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_g2an_gait_bal.py`](src/verify_g2an_gait_bal.py), [`lean/G2anGaitBal.lean`](lean/G2anGaitBal.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Thomas Gosney, Marios Impraimakis ([arXiv:2612.03846](https://arxiv.org/abs/2612.03846), *G2AN: Wasserstein generative adversarial networks with multi-conditional classification for gait signals in extreme data scarcity*) study G2AN: Wasserstein generative adversarial networks with multi-conditional classification for gait signals in extreme data scarcity.

## Our Verified Contribution

1. **Universal minority-class WGAN rebalancing theorem (`nmin < nmaj`, `nsyn = nmaj - nmin`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (`G2AN` Parkinson's Gait WGAN Augmentation: Exact Minority-Class Rebalancing) (Python `0/0/0`, `28d996c7290b19e8`):** exact-Q/integer verification.
