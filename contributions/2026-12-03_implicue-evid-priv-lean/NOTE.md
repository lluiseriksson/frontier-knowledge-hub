# ImpliCue: A Benchmark for Implicit Personal Attribute Inference from Conversational Cues: Constructive Lean 4 Universal leakage-inflation bound proving ungrounded prior guesses (`0 < nGuess`) strictly inflate raw attribute-inference accuracy above true cue-supported leakage (`nEvid < nEvid + nGuess`)

- **Original Paper:** Chaerin Lee, Sohee Park, Minseo Park, Wonho Lee, Seunghee Ryu, Daeseon Choi, [arXiv:2612.04019](https://arxiv.org/abs/2612.04019)
- **Date (UTC):** 2026-12-04T02:34:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8591ccd20ba60c99`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_implicue_evid_priv.py`](src/verify_implicue_evid_priv.py), [`lean/ImplicueEvidPriv.lean`](lean/ImplicueEvidPriv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chaerin Lee, Sohee Park, Minseo Park, Wonho Lee, Seunghee Ryu, Daeseon Choi ([arXiv:2612.04019](https://arxiv.org/abs/2612.04019), *ImpliCue: A Benchmark for Implicit Personal Attribute Inference from Conversational Cues*) study ImpliCue: A Benchmark for Implicit Personal Attribute Inference from Conversational Cues.

## Our Verified Contribution

1. **Universal leakage-inflation bound proving ungrounded prior guesses (`0 < nGuess`) strictly inflate raw attribute-inference accuracy above true cue-supported leakage (`nEvid < nEvid + nGuess`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ImpliCue Evidence-Grounded Privacy Leakage vs Prior-Guess Inflation) (Python `0/0/0`, `8591ccd20ba60c99`):** exact-Q/integer verification.
