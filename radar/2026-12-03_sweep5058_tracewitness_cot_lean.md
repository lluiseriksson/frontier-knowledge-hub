# Sweep #5058 — TraceWitness: Evidence-Grounded Evaluation of Chain-of-Thought Reconstructions: Constructive Lean 4 Universal CoT-Witness Grounding Conservation proving reconstructed reasoning steps `nTot` split into witness-supported `nGrd` and unsupported steps `nUngrd` (`nGrd + nUngrd = nTot`) satisfy `nGrd <= nTot ∧ nTot - nGrd = nUngrd` (`arXiv:2612.05074`)

- **Date (UTC):** 2026-12-04T19:00:07Z
- **Original author(s):** Qi Wang, Han Zheng, Chengcheng Wan, YuYang Zhao ([arXiv:2612.05074](https://arxiv.org/abs/2612.05074))
- **Contribution:** `contributions/2026-12-04_tracewitness-cot-lean` (#4912)
- **Verification:** Python `0/0/0` (`0a45da244f9f1b57`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal CoT-Witness Grounding Conservation proving reconstructed reasoning steps `nTot` split into witness-supported `nGrd` and unsupported steps `nUngrd` (`nGrd + nUngrd = nTot`) satisfy `nGrd <= nTot ∧ nTot - nGrd = nUngrd` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (TraceWitness Evidence-Grounded Chain-of-Thought Step Conservation) (`0/0/0`):** exact arithmetic audit (`0a45da244f9f1b57`).
