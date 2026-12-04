# The Good, the Bad, and the Spurious: Interpreting and Editing Sparse Features in Vision-Language Models for Video Anomaly Detection: Constructive Lean 4 Universal Sparse-Feature Editing Conservation proving pruning `fSpur >= 1` spurious dictionary features (`fGood + fBad + fSpur = fTot`) strictly reduces active causal+anomaly feature footprint `fGood + fBad < fTot`

- **Original Paper:** Juheon Park, Hankyul Jo, Haedong Jeong, Jaehyup Lee, [arXiv:2612.05272](https://arxiv.org/abs/2612.05272)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6bec0ba89df6217b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sae_vad_spurious.py`](src/verify_sae_vad_spurious.py), [`lean/SaeVadSpurious.lean`](lean/SaeVadSpurious.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Juheon Park, Hankyul Jo, Haedong Jeong, Jaehyup Lee ([arXiv:2612.05272](https://arxiv.org/abs/2612.05272), *The Good, the Bad, and the Spurious: Interpreting and Editing Sparse Features in Vision-Language Models for Video Anomaly Detection*) study The Good, the Bad, and the Spurious: Interpreting and Editing Sparse Features in Vision-Language Models for Video Anomaly Detection.

## Our Verified Contribution

1. **Universal Sparse-Feature Editing Conservation proving pruning `fSpur >= 1` spurious dictionary features (`fGood + fBad + fSpur = fTot`) strictly reduces active causal+anomaly feature footprint `fGood + fBad < fTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sparse-Feature VLM Video-Anomaly Good-Bad-Spurious Tri-Partition Conservation) (Python `0/0/0`, `6bec0ba89df6217b`):** exact-Q/integer verification.
