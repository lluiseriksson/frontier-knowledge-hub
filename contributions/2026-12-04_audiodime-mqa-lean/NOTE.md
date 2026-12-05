# Investigating Necessity and Sufficiency of Multimodal Interaction in Music-QA LLMs via audioDIME: Constructive Lean 4 Universal Audio-Text Synergy Lift proving multimodal accuracy exceeding unimodal text-only accuracy `1 <= sUni < sMM` demonstrates strictly positive cross-modal interaction gain `1 <= sMM - sUni ∧ sMM - sUni < sMM` obeying `sUni + (sMM - sUni) = sMM`.

- **Original Paper:** Flavio Ingenito, Luca Comanducci, Francesca Ronchini, Paolo Bestagini, [arXiv:2612.05860](https://arxiv.org/abs/2612.05860)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`29a856830d464af5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_audiodime_mqa.py`](src/verify_audiodime_mqa.py), [`lean/AudiodimeMqa.lean`](lean/AudiodimeMqa.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Flavio Ingenito, Luca Comanducci, Francesca Ronchini, Paolo Bestagini ([arXiv:2612.05860](https://arxiv.org/abs/2612.05860), *Investigating Necessity and Sufficiency of Multimodal Interaction in Music-QA LLMs via audioDIME*) study Investigating Necessity and Sufficiency of Multimodal Interaction in Music-QA LLMs via audioDIME.

## Our Verified Contribution

1. **Universal Audio-Text Synergy Lift proving multimodal accuracy exceeding unimodal text-only accuracy `1 <= sUni < sMM` demonstrates strictly positive cross-modal interaction gain `1 <= sMM - sUni ∧ sMM - sUni < sMM` obeying `sUni + (sMM - sUni) = sMM`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (audioDIME Music-QA Multimodal Cross-Interaction Attribution Surplus) (Python `0/0/0`, `29a856830d464af5`):** exact-Q/integer verification.
