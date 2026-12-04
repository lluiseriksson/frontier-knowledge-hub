# PathoInvariant-PD: Mechanism-Guided, Domain-Invariant Learning for Early Parkinson's Disease Detection from Blood Transcriptomes: Constructive Lean 4 Universal cohort batch-shift invariance proving pairwise within-sample gene expression contrasts `(s1 + b) - (s2 + b) = s1 - s2` cancel arbitrary laboratory batch offsets `b` identically

- **Original Paper:** Yassine Himeur, Khadija Slimani, Mohammad Abbadi, Shadi Atalla, [arXiv:2612.00417](https://arxiv.org/abs/2612.00417)
- **Date (UTC):** 2026-12-04T02:34:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`589e366ad2e754d6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pathoinvariant_batch.py`](src/verify_pathoinvariant_batch.py), [`lean/PathoinvariantBatch.lean`](lean/PathoinvariantBatch.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yassine Himeur, Khadija Slimani, Mohammad Abbadi, Shadi Atalla ([arXiv:2612.00417](https://arxiv.org/abs/2612.00417), *PathoInvariant-PD: Mechanism-Guided, Domain-Invariant Learning for Early Parkinson's Disease Detection from Blood Transcriptomes*) study PathoInvariant-PD: Mechanism-Guided, Domain-Invariant Learning for Early Parkinson's Disease Detection from Blood Transcriptomes.

## Our Verified Contribution

1. **Universal cohort batch-shift invariance proving pairwise within-sample gene expression contrasts `(s1 + b) - (s2 + b) = s1 - s2` cancel arbitrary laboratory batch offsets `b` identically (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (PathoInvariant-PD Blood Transcriptome Batch-Offset Cancellation) (Python `0/0/0`, `589e366ad2e754d6`):** exact-Q/integer verification.
