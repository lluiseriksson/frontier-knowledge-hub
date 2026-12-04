# Measuring Agentic Physical Reasoning: Constructive Lean 4 Universal simulator-grounded failure decomposition proving `act <= perc <= total` splits total task failures `total - act` into perception errors `total - perc` plus perception-to-action translation loss `perc - act`

- **Original Paper:** Heekyung Lee, Zirui Wang, Fiona Ryan, David M. Chan, Trevor Darrell, Yutong Bai, [arXiv:2612.03204](https://arxiv.org/abs/2612.03204)
- **Date (UTC):** 2026-12-04T02:34:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`12eadd0a9e365100`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_apro_perc_to_act_gap.py`](src/verify_apro_perc_to_act_gap.py), [`lean/AproPercToActGap.lean`](lean/AproPercToActGap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Heekyung Lee, Zirui Wang, Fiona Ryan, David M. Chan, Trevor Darrell, Yutong Bai ([arXiv:2612.03204](https://arxiv.org/abs/2612.03204), *Measuring Agentic Physical Reasoning*) study Measuring Agentic Physical Reasoning.

## Our Verified Contribution

1. **Universal simulator-grounded failure decomposition proving `act <= perc <= total` splits total task failures `total - act` into perception errors `total - perc` plus perception-to-action translation loss `perc - act` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (APRO Physical Perception-to-Action Translation Bottleneck Decomposition) (Python `0/0/0`, `12eadd0a9e365100`):** exact-Q/integer verification.
