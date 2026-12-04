# System Prompt Extraction against Vision-Language Models: Constructive Lean 4 Universal Prompt-Leakage Token Conservation proving leaked system-prompt tokens `tLeak` plus unextracted protected tokens `tProt` (`tLeak + tProt = tTot`) enforce `tLeak <= tTot ∧ tTot - tLeak = tProt`

- **Original Paper:** Khanh Nguyen, Raouf Kerkouche, Mario Fritz, Dimosthenis Karatzas, [arXiv:2612.05070](https://arxiv.org/abs/2612.05070)
- **Date (UTC):** 2026-12-04T19:00:06Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5e721de8c16bf721`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sys_prompt_vlm.py`](src/verify_sys_prompt_vlm.py), [`lean/SysPromptVlm.lean`](lean/SysPromptVlm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Khanh Nguyen, Raouf Kerkouche, Mario Fritz, Dimosthenis Karatzas ([arXiv:2612.05070](https://arxiv.org/abs/2612.05070), *System Prompt Extraction against Vision-Language Models*) study System Prompt Extraction against Vision-Language Models.

## Our Verified Contribution

1. **Universal Prompt-Leakage Token Conservation proving leaked system-prompt tokens `tLeak` plus unextracted protected tokens `tProt` (`tLeak + tProt = tTot`) enforce `tLeak <= tTot ∧ tTot - tLeak = tProt` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (VLM System-Prompt Extraction Leaked-vs-Protected Token Conservation) (Python `0/0/0`, `5e721de8c16bf721`):** exact-Q/integer verification.
