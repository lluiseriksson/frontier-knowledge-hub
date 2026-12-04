# Beyond Refusal: Auditing Internal Representations After Safety Fine-Tuning in Romanized Hindi: Constructive Lean 4 Universal Safety-Audit Conservation proving unsafe Romanized-Hindi prompts `nTot` split into refused `nRef` and unsafe completions `nLeak` (`nRef + nLeak = nTot`) satisfy `nRef <= nTot ∧ nTot - nRef = nLeak`

- **Original Paper:** Trizal Garg, Aarya Jain, Namah Gupta, Aditya Sharan, [arXiv:2612.05012](https://arxiv.org/abs/2612.05012)
- **Date (UTC):** 2026-12-04T18:59:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4592176dbec9ce09`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rom_hindi_safety.py`](src/verify_rom_hindi_safety.py), [`lean/RomHindiSafety.lean`](lean/RomHindiSafety.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Trizal Garg, Aarya Jain, Namah Gupta, Aditya Sharan ([arXiv:2612.05012](https://arxiv.org/abs/2612.05012), *Beyond Refusal: Auditing Internal Representations After Safety Fine-Tuning in Romanized Hindi*) study Beyond Refusal: Auditing Internal Representations After Safety Fine-Tuning in Romanized Hindi.

## Our Verified Contribution

1. **Universal Safety-Audit Conservation proving unsafe Romanized-Hindi prompts `nTot` split into refused `nRef` and unsafe completions `nLeak` (`nRef + nLeak = nTot`) satisfy `nRef <= nTot ∧ nTot - nRef = nLeak` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Romanized Hindi Safety Fine-Tuning Refusal-vs-Leakage Audit Conservation) (Python `0/0/0`, `4592176dbec9ce09`):** exact-Q/integer verification.
