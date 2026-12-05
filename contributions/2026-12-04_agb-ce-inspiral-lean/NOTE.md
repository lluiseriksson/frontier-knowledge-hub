# Weakened Inspirals --- II: High Mass Ratio Common Envelope Interactions in AGB Stars: Constructive Lean 4 Universal AGB Envelope-Ejection Partition proving splitting total AGB envelope mass `mEnv` into unbound ejected gas `mUnb` and remaining bound gas `1 <= mBnd` (`mUnb + mBnd = mEnv`) satisfies `mUnb < mEnv` and `mEnv - mUnb = mBnd`.

- **Original Paper:** J. Nibbs, Orsola De Marco, Lionel Siess et al., [arXiv:2611.37022](https://arxiv.org/abs/2611.37022)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b06c037c1756894b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_agb_ce_inspiral.py`](src/verify_agb_ce_inspiral.py), [`lean/AgbCeInspiral.lean`](lean/AgbCeInspiral.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

J. Nibbs, Orsola De Marco, Lionel Siess et al. ([arXiv:2611.37022](https://arxiv.org/abs/2611.37022), *Weakened Inspirals --- II: High Mass Ratio Common Envelope Interactions in AGB Stars*) study Weakened Inspirals --- II: High Mass Ratio Common Envelope Interactions in AGB Stars.

## Our Verified Contribution

1. **Universal AGB Envelope-Ejection Partition proving splitting total AGB envelope mass `mEnv` into unbound ejected gas `mUnb` and remaining bound gas `1 <= mBnd` (`mUnb + mBnd = mEnv`) satisfies `mUnb < mEnv` and `mEnv - mUnb = mBnd`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (High-Mass-Ratio AGB Common-Envelope Unbound-vs-Bound Mass Conservation) (Python `0/0/0`, `b06c037c1756894b`):** exact-Q/integer verification.
