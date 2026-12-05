# Signals, Not Verdicts: Stateful Runtime Protection for Tool-Using Agents: Constructive Lean 4 Universal Stateful-Signal Escalation proving positive risk signals `1 <= s2, 1 <= s3` accumulate strictly `s1 < s1 + s2 < s1 + s2 + s3` so a multi-step attack crossing threshold `tau <= s1 + s2 + s3` is caught even when each step is individually below `tau`

- **Original Paper:** Tiancheng Zhu, Mingjie Chen, Mingxue Zhang, Tian Gao, Rui Yang, Yuxuan Xi, Chaohui Xu, Shifeng Peng, Shuang Huang, Junhua Liu, Cong Liu, Guoping Hu, Kui Ren, [arXiv:2612.06137](https://arxiv.org/abs/2612.06137)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a7467106f171475b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_stateful_rt_agt.py`](src/verify_stateful_rt_agt.py), [`lean/StatefulRtAgt.lean`](lean/StatefulRtAgt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tiancheng Zhu, Mingjie Chen, Mingxue Zhang, Tian Gao, Rui Yang, Yuxuan Xi, Chaohui Xu, Shifeng Peng, Shuang Huang, Junhua Liu, Cong Liu, Guoping Hu, Kui Ren ([arXiv:2612.06137](https://arxiv.org/abs/2612.06137), *Signals, Not Verdicts: Stateful Runtime Protection for Tool-Using Agents*) study Signals, Not Verdicts: Stateful Runtime Protection for Tool-Using Agents.

## Our Verified Contribution

1. **Universal Stateful-Signal Escalation proving positive risk signals `1 <= s2, 1 <= s3` accumulate strictly `s1 < s1 + s2 < s1 + s2 + s3` so a multi-step attack crossing threshold `tau <= s1 + s2 + s3` is caught even when each step is individually below `tau` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Stateful Runtime Tool-Agent Cumulative Risk-Signal Escalation Bound) (Python `0/0/0`, `a7467106f171475b`):** exact-Q/integer verification.
