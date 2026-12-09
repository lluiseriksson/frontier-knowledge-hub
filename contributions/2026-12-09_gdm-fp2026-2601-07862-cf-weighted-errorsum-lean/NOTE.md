# formal-papers-2026: Weighted Error-Sum Identities for Periodic Continued Fractions (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Calderon-Kalinin), [github:google-deepmind/formal-papers-2026/2601.07862](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07862)
- **Date (UTC):** 2026-12-09T20:38:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fcc3df35df8f6b1b`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_cf_weighted_errorsum.py`](src/verify_gdm_cf_weighted_errorsum.py), [`lean/GdmCfWeightedErrorsum.lean`](lean/GdmCfWeightedErrorsum.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.07862](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07862)) formalizes Calderon and Kalinin's weighted error-sum identities for periodic continued fractions in Lean 4.

## Our Verified Contribution

1. **Universal Convergent Error-Sum Conservation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Continued-Fraction Error-Sum Audit (Python `0/0/0`, `fcc3df35df8f6b1b`):** exact rational/integer audit.
