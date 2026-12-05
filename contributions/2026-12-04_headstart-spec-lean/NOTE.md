# HeadStart: Verifier-Guided Parallel Drafting for Speculative Decoding: Constructive Lean 4 Universal Parallel-Draft Token Speedup proving accepting `kAcc >= 1` verifier-guided draft tokens per pass across `p >= 1` verification steps strictly beats 1-token decoding `p < p * (kAcc + 1)` by exact `p * kAcc`

- **Original Paper:** Disha Maheshwari, Yong Liu, Yingyan Celine Lin, [arXiv:2612.06227](https://arxiv.org/abs/2612.06227)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`87c97d6a0fed5a8a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_headstart_spec.py`](src/verify_headstart_spec.py), [`lean/HeadstartSpec.lean`](lean/HeadstartSpec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Disha Maheshwari, Yong Liu, Yingyan Celine Lin ([arXiv:2612.06227](https://arxiv.org/abs/2612.06227), *HeadStart: Verifier-Guided Parallel Drafting for Speculative Decoding*) study HeadStart: Verifier-Guided Parallel Drafting for Speculative Decoding.

## Our Verified Contribution

1. **Universal Parallel-Draft Token Speedup proving accepting `kAcc >= 1` verifier-guided draft tokens per pass across `p >= 1` verification steps strictly beats 1-token decoding `p < p * (kAcc + 1)` by exact `p * kAcc` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (HeadStart Verifier-Guided Parallel Speculative Drafting Throughput Bound) (Python `0/0/0`, `87c97d6a0fed5a8a`):** exact-Q/integer verification.
