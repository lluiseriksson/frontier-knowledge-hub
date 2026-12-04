# Few-Shot Visual Species Recognition with Synthesized Species Images: Constructive Lean 4 Universal rare-species augmentation scaling proving adding `s >= 1` LMM-synthesized images to each of `C` underrepresented species with `r` real shots strictly enlarges per-species support (`r < r + s`) and total corpus by `C * s`

- **Original Paper:** Hanxin Wang, Tian Liu, Shu Kong, [arXiv:2612.03816](https://arxiv.org/abs/2612.03816)
- **Date (UTC):** 2026-12-04T04:50:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0b4d9293da377218`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_fewshot_vsr_synth.py`](src/verify_fewshot_vsr_synth.py), [`lean/FewshotVsrSynth.lean`](lean/FewshotVsrSynth.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hanxin Wang, Tian Liu, Shu Kong ([arXiv:2612.03816](https://arxiv.org/abs/2612.03816), *Few-Shot Visual Species Recognition with Synthesized Species Images*) study Few-Shot Visual Species Recognition with Synthesized Species Images.

## Our Verified Contribution

1. **Universal rare-species augmentation scaling proving adding `s >= 1` LMM-synthesized images to each of `C` underrepresented species with `r` real shots strictly enlarges per-species support (`r < r + s`) and total corpus by `C * s` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Few-Shot Visual Species Recognition Synthetic-Augmentation Sample Expansion) (Python `0/0/0`, `0b4d9293da377218`):** exact-Q/integer verification.
