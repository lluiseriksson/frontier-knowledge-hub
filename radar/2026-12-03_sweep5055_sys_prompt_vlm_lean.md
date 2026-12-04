# Sweep #5055 — System Prompt Extraction against Vision-Language Models: Constructive Lean 4 Universal Prompt-Leakage Token Conservation proving leaked system-prompt tokens `tLeak` plus unextracted protected tokens `tProt` (`tLeak + tProt = tTot`) enforce `tLeak <= tTot ∧ tTot - tLeak = tProt` (`arXiv:2612.05070`)

- **Date (UTC):** 2026-12-04T19:00:06Z
- **Original author(s):** Khanh Nguyen, Raouf Kerkouche, Mario Fritz, Dimosthenis Karatzas ([arXiv:2612.05070](https://arxiv.org/abs/2612.05070))
- **Contribution:** `contributions/2026-12-04_sys-prompt-vlm-lean` (#4909)
- **Verification:** Python `0/0/0` (`5e721de8c16bf721`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Prompt-Leakage Token Conservation proving leaked system-prompt tokens `tLeak` plus unextracted protected tokens `tProt` (`tLeak + tProt = tTot`) enforce `tLeak <= tTot ∧ tTot - tLeak = tProt` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (VLM System-Prompt Extraction Leaked-vs-Protected Token Conservation) (`0/0/0`):** exact arithmetic audit (`5e721de8c16bf721`).
