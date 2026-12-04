# Recoverability Is Not Rule Learning: A Diagnostic Framework for Phonological Probing of Speech SSL Models: Constructive Lean 4 Universal probing-generalization gap proving whenever linear probe recoverability strictly exceeds held-out phonological rule generalization (`rGen < rRec`), surface-memorization excess `rRec - rGen` is strictly positive (`1 <= rRec - rGen` and `rGen + (rRec - rGen) = rRec`)

- **Original Paper:** Sneha Ray Barman, Neeraj Kumar Sharma, Shakuntala Mahanta, [arXiv:2612.01164](https://arxiv.org/abs/2612.01164)
- **Date (UTC):** 2026-12-04T09:45:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8772cfc274930dc8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_speech_ssl_rule_gap.py`](src/verify_speech_ssl_rule_gap.py), [`lean/SpeechSslRuleGap.lean`](lean/SpeechSslRuleGap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sneha Ray Barman, Neeraj Kumar Sharma, Shakuntala Mahanta ([arXiv:2612.01164](https://arxiv.org/abs/2612.01164), *Recoverability Is Not Rule Learning: A Diagnostic Framework for Phonological Probing of Speech SSL Models*) study Recoverability Is Not Rule Learning: A Diagnostic Framework for Phonological Probing of Speech SSL Models.

## Our Verified Contribution

1. **Universal probing-generalization gap proving whenever linear probe recoverability strictly exceeds held-out phonological rule generalization (`rGen < rRec`), surface-memorization excess `rRec - rGen` is strictly positive (`1 <= rRec - rGen` and `rGen + (rRec - rGen) = rRec`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Speech-SSL Phonological Probing Recoverability-vs-Rule Gap) (Python `0/0/0`, `8772cfc274930dc8`):** exact-Q/integer verification.
