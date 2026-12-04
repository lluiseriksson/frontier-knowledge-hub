# A Closer Look at the Quality of NPM Dataset for Malicious Code Detection: Constructive Lean 4 Universal dataset-deduplication bound proving removing `1 <= d <= raw` duplicate malicious packages strictly shrinks true distinct test size (`raw - d < raw`) while conserving `(raw - d) + d = raw`

- **Original Paper:** Xuetao Li, Yuxia Zhang, Bohan Wang, Bihuan Chen, Yiheng Huang, Hui Liu, [arXiv:2612.00737](https://arxiv.org/abs/2612.00737)
- **Date (UTC):** 2026-12-04T04:50:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b90dc47fb956b706`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_npm_malcode_dedup.py`](src/verify_npm_malcode_dedup.py), [`lean/NpmMalcodeDedup.lean`](lean/NpmMalcodeDedup.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xuetao Li, Yuxia Zhang, Bohan Wang, Bihuan Chen, Yiheng Huang, Hui Liu ([arXiv:2612.00737](https://arxiv.org/abs/2612.00737), *A Closer Look at the Quality of NPM Dataset for Malicious Code Detection*) study A Closer Look at the Quality of NPM Dataset for Malicious Code Detection.

## Our Verified Contribution

1. **Universal dataset-deduplication bound proving removing `1 <= d <= raw` duplicate malicious packages strictly shrinks true distinct test size (`raw - d < raw`) while conserving `(raw - d) + d = raw` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (NPM Malicious-Package Dataset Deduplication True-Sample Reduction Bound) (Python `0/0/0`, `b90dc47fb956b706`):** exact-Q/integer verification.
