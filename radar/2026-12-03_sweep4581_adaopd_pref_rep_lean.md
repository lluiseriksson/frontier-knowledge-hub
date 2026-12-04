# Sweep #4581 — AdaOPD: Multi-Turn Adaptive On-Policy Distillation of LLM Agents with Prefix Replay: Constructive Lean 4 Universal Prefix-Replay Token Savings proving positive cached prefix tokens `nPref >= 1` under `nSuf + nPref = nFull` guarantee suffix generation strictly below full rollout `nSuf < nFull` (`arXiv:2612.00078`)

- **Date (UTC):** 2026-12-04T12:06:32Z
- **Original author(s):** Xiaolin Zhou, Jinbo Liu, Zheng Luo, Xiyang Hu ([arXiv:2612.00078](https://arxiv.org/abs/2612.00078))
- **Contribution:** `contributions/2026-12-04_adaopd-pref-rep-lean` (#4478)
- **Verification:** Python `0/0/0` (`84054091c4eb3799`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Prefix-Replay Token Savings proving positive cached prefix tokens `nPref >= 1` under `nSuf + nPref = nFull` guarantee suffix generation strictly below full rollout `nSuf < nFull` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (AdaOPD Multi-Turn Prefix-Replay Compute Savings Bound) (`0/0/0`):** exact arithmetic audit (`84054091c4eb3799`).
