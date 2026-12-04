# Measuring Session State Recovery for Crashed LLM Agents: Constructive Lean 4 Universal Session-State Recovery Conservation proving recovered plus lost state tokens `nRec + nLost = nTotal` implies `nRec <= nTotal ∧ nTotal - nRec = nLost`

- **Original Paper:** Sahil Suneja, Evaline Ju, Maia Iyer, Malgorzata Steinder, Fabio Oliveira, [arXiv:2612.00477](https://arxiv.org/abs/2612.00477)
- **Date (UTC):** 2026-12-04T12:06:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`03b55e436f738e6a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_crash_sess_recov.py`](src/verify_crash_sess_recov.py), [`lean/CrashSessRecov.lean`](lean/CrashSessRecov.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sahil Suneja, Evaline Ju, Maia Iyer, Malgorzata Steinder, Fabio Oliveira ([arXiv:2612.00477](https://arxiv.org/abs/2612.00477), *Measuring Session State Recovery for Crashed LLM Agents*) study Measuring Session State Recovery for Crashed LLM Agents.

## Our Verified Contribution

1. **Universal Session-State Recovery Conservation proving recovered plus lost state tokens `nRec + nLost = nTotal` implies `nRec <= nTotal ∧ nTotal - nRec = nLost` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Crashed LLM Agent Session State Recovery Conservation) (Python `0/0/0`, `03b55e436f738e6a`):** exact-Q/integer verification.
