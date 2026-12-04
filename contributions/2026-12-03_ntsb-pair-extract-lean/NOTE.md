# Generalist Terminal-Use Agents for Event Extraction in Aviation Accident Investigations: Constructive Lean 4 Universal joint-pair extraction soundness proving `(occOk && phaseOk = true)` implies both occurrence-code and phase-of-flight-code match simultaneously (`occOk = true ∧ phaseOk = true`)

- **Original Paper:** Jaya Adithya Pavuluri, Ming Shen, Ben Zhou, [arXiv:2612.04222](https://arxiv.org/abs/2612.04222)
- **Date (UTC):** 2026-12-04T02:34:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`800e75fa6a32dd6c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ntsb_pair_extract.py`](src/verify_ntsb_pair_extract.py), [`lean/NtsbPairExtract.lean`](lean/NtsbPairExtract.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jaya Adithya Pavuluri, Ming Shen, Ben Zhou ([arXiv:2612.04222](https://arxiv.org/abs/2612.04222), *Generalist Terminal-Use Agents for Event Extraction in Aviation Accident Investigations*) study Generalist Terminal-Use Agents for Event Extraction in Aviation Accident Investigations.

## Our Verified Contribution

1. **Universal joint-pair extraction soundness proving `(occOk && phaseOk = true)` implies both occurrence-code and phase-of-flight-code match simultaneously (`occOk = true ∧ phaseOk = true`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (NTSB Aviation Accident Joint Occurrence-Phase Extraction Dominance) (Python `0/0/0`, `800e75fa6a32dd6c`):** exact-Q/integer verification.
