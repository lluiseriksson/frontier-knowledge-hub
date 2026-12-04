# Retail Merchandise Planning using Reinforcement Learning: Constructive Lean 4 Universal open-to-buy conservation proving shifting `d <= bRes` merchandise budget from seasonal reserve into active SKU buys preserves total retail budget (`(bAct + d) + (bRes - d) = bAct + bRes`)

- **Original Paper:** Ankur Verma, Namrata Gupta, Siddharth Shahi, Ankit Raj, Vasu Bhanderi, Vishnu Bhanderi, [arXiv:2612.00913](https://arxiv.org/abs/2612.00913)
- **Date (UTC):** 2026-12-04T12:05:33Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b6098e5b339041eb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_retail_merch_rl_cap.py`](src/verify_retail_merch_rl_cap.py), [`lean/RetailMerchRlCap.lean`](lean/RetailMerchRlCap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ankur Verma, Namrata Gupta, Siddharth Shahi, Ankit Raj, Vasu Bhanderi, Vishnu Bhanderi ([arXiv:2612.00913](https://arxiv.org/abs/2612.00913), *Retail Merchandise Planning using Reinforcement Learning*) study Retail Merchandise Planning using Reinforcement Learning.

## Our Verified Contribution

1. **Universal open-to-buy conservation proving shifting `d <= bRes` merchandise budget from seasonal reserve into active SKU buys preserves total retail budget (`(bAct + d) + (bRes - d) = bAct + bRes`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Retail Merchandise-Planning RL Open-to-Buy Budget Conservation) (Python `0/0/0`, `b6098e5b339041eb`):** exact-Q/integer verification.
