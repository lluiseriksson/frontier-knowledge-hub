# Same Request, Another Script, Opposite Verdicts: LLM Safety Judges on Script-Swapped Jailbreaks: Constructive Lean 4 Universal Script-Swap Consistency Loss proving positive opposite-verdict flips `1 <= nFlip <= nOrig` strictly lower script-invariant safety hits `nOrig - nFlip < nOrig` with exact partition `(nOrig - nFlip) + nFlip = nOrig`

- **Original Paper:** Sarthak Senapati, Parijat Chatterjee, Sutanshu Saksena Raj, Daksh Maan, Avinash Benki, [arXiv:2612.05682](https://arxiv.org/abs/2612.05682)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`473c141f11ae3c1b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_script_swap_jb.py`](src/verify_script_swap_jb.py), [`lean/ScriptSwapJb.lean`](lean/ScriptSwapJb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sarthak Senapati, Parijat Chatterjee, Sutanshu Saksena Raj, Daksh Maan, Avinash Benki ([arXiv:2612.05682](https://arxiv.org/abs/2612.05682), *Same Request, Another Script, Opposite Verdicts: LLM Safety Judges on Script-Swapped Jailbreaks*) study Same Request, Another Script, Opposite Verdicts: LLM Safety Judges on Script-Swapped Jailbreaks.

## Our Verified Contribution

1. **Universal Script-Swap Consistency Loss proving positive opposite-verdict flips `1 <= nFlip <= nOrig` strictly lower script-invariant safety hits `nOrig - nFlip < nOrig` with exact partition `(nOrig - nFlip) + nFlip = nOrig` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Script-Swapped Jailbreak Judge Verdict-Consistency Degradation) (Python `0/0/0`, `473c141f11ae3c1b`):** exact-Q/integer verification.
