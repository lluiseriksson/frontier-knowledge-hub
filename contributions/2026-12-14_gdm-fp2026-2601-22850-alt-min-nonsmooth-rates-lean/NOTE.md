# formal-papers-2026: Alternating Minimization Rates in Nonsmooth Nonconvex Opt (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Bento-Mordukhovich-Mota), [github:google-deepmind/formal-papers-2026/2601.22850](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.22850)
- **Date (UTC):** 2026-12-14T17:04:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cf8a9fb9d371fb74`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_alt_min_nonsmooth_rates.py`](src/verify_gdm_alt_min_nonsmooth_rates.py), [`lean/GdmAltMinNonsmoothRates.lean`](lean/GdmAltMinNonsmoothRates.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.22850](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.22850)) formalizes Bento, Mordukhovich, and Mota's convergence rates for alternating minimization in structured nonsmooth nonconvex optimization in Lean 4.

## Our Verified Contribution

1. **Universal KL-Alternating Descent Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Alternating Minimization Rate Audit (Python `0/0/0`, `cf8a9fb9d371fb74`):** exact rational/integer audit.
