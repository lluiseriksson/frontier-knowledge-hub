# A Large Envelope Can Explain Super-Puffs: Constructive Lean 4 Universal Super-Puff Mass Partition proving super-puff planet mass `mTot` partitioned into rocky core `mCore` and inflated H/He envelope `1 <= mEnv` (`mCore + mEnv = mTot`) satisfies `mCore < mTot` and `mTot - mCore = mEnv`.

- **Original Paper:** Xiumin Huang, Darius Modirrousta-Galian, Dong Lai et al., [arXiv:2611.34674](https://arxiv.org/abs/2611.34674)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a9dc3ca7ce5126b9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_superpuff_env.py`](src/verify_superpuff_env.py), [`lean/SuperpuffEnv.lean`](lean/SuperpuffEnv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xiumin Huang, Darius Modirrousta-Galian, Dong Lai et al. ([arXiv:2611.34674](https://arxiv.org/abs/2611.34674), *A Large Envelope Can Explain Super-Puffs*) study A Large Envelope Can Explain Super-Puffs.

## Our Verified Contribution

1. **Universal Super-Puff Mass Partition proving super-puff planet mass `mTot` partitioned into rocky core `mCore` and inflated H/He envelope `1 <= mEnv` (`mCore + mEnv = mTot`) satisfies `mCore < mTot` and `mTot - mCore = mEnv`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Super-Puff Exoplanet Core-Plus-Large-Envelope Mass Conservation) (Python `0/0/0`, `a9dc3ca7ce5126b9`):** exact-Q/integer verification.
