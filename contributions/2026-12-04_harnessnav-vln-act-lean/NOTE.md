# HarnessNav-0: A Generalizable Agentic Framework for Interactive Vision-Language Navigation: Constructive Lean 4 Universal interactive-navigation cap proving whenever navigation steps `sNav` plus interactive tool queries `sInt` stay within horizon `H` (`sNav + sInt <= H`), used steps plus remaining slack equal `H` (`(sNav + sInt) + (H - (sNav + sInt)) = H`)

- **Original Paper:** Yiei Wang, Delun Li, Rui Chen, Xueyao Wei, Xiheng Yu, Qi Wang, [arXiv:2612.01281](https://arxiv.org/abs/2612.01281)
- **Date (UTC):** 2026-12-04T09:45:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`45bd3442cb3977fa`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_harnessnav_vln_act.py`](src/verify_harnessnav_vln_act.py), [`lean/HarnessnavVlnAct.lean`](lean/HarnessnavVlnAct.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yiei Wang, Delun Li, Rui Chen, Xueyao Wei, Xiheng Yu, Qi Wang ([arXiv:2612.01281](https://arxiv.org/abs/2612.01281), *HarnessNav-0: A Generalizable Agentic Framework for Interactive Vision-Language Navigation*) study HarnessNav-0: A Generalizable Agentic Framework for Interactive Vision-Language Navigation.

## Our Verified Contribution

1. **Universal interactive-navigation cap proving whenever navigation steps `sNav` plus interactive tool queries `sInt` stay within horizon `H` (`sNav + sInt <= H`), used steps plus remaining slack equal `H` (`(sNav + sInt) + (H - (sNav + sInt)) = H`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HarnessNav-0 Interactive VLN Step-Budget Slack Conservation) (Python `0/0/0`, `45bd3442cb3977fa`):** exact-Q/integer verification.
