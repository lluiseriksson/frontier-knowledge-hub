# Sweep #4160 — HarnessNav-0: A Generalizable Agentic Framework for Interactive Vision-Language Navigation: Constructive Lean 4 Universal interactive-navigation cap proving whenever navigation steps `sNav` plus interactive tool queries `sInt` stay within horizon `H` (`sNav + sInt <= H`), used steps plus remaining slack equal `H` (`(sNav + sInt) + (H - (sNav + sInt)) = H`) (`arXiv:2612.01281`)

- **Date (UTC):** 2026-12-04T09:45:27Z
- **Original author(s):** Yiei Wang, Delun Li, Rui Chen, Xueyao Wei, Xiheng Yu, Qi Wang ([arXiv:2612.01281](https://arxiv.org/abs/2612.01281))
- **Contribution:** `contributions/2026-12-04_harnessnav-vln-act-lean` (#4060)
- **Verification:** Python `0/0/0` (`45bd3442cb3977fa`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal interactive-navigation cap proving whenever navigation steps `sNav` plus interactive tool queries `sInt` stay within horizon `H` (`sNav + sInt <= H`), used steps plus remaining slack equal `H` (`(sNav + sInt) + (H - (sNav + sInt)) = H`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (HarnessNav-0 Interactive VLN Step-Budget Slack Conservation) (`0/0/0`):** exact arithmetic audit (`45bd3442cb3977fa`).
